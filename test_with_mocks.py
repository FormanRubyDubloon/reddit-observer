# test_with_mocks.py
#
# Test the full pipeline using mock data (no Reddit API credentials needed).
# Run: python test_with_mocks.py

import yaml
import time
from mock_data import MOCK_POSTS
from classifier import Classifier
from dedup import DedupStore
from output_writer import OutputWriter

TEST_DB = "test_processed.db"
TEST_CSV = "output/test_observations.csv"


def main():
    # Load config (only need the Anthropic key)
    with open("config.yaml") as f:
        config = yaml.safe_load(f)

    classifier = Classifier(
        api_key=config["anthropic"]["api_key"],
        model=config["anthropic"]["model"],
    )
    dedup = DedupStore(db_path=TEST_DB)
    writer = OutputWriter(csv_path=TEST_CSV)

    threshold = config["filters"]["relevance_threshold"]
    observations = []
    total = len(MOCK_POSTS)

    print(f"Running classifier on {total} mock posts...\n")

    for i, post in enumerate(MOCK_POSTS, 1):
        label = f"r/{post.subreddit}"
        snippet = (post.title or post.body[:60]).strip()
        print(f"[{i}/{total}] {label}: {snippet[:70]}...")

        if dedup.is_processed(post.id):
            print("  ↳ Already processed, skipping")
            continue

        obs = classifier.classify(post)
        dedup.mark_processed(post.id)

        if obs is None:
            print("  ↳ Classified as irrelevant")
        elif obs.relevance_score < threshold:
            print(f"  ↳ Below threshold ({obs.relevance_score}/{threshold})")
        else:
            observations.append(obs)
            print(f"  ↳ [{obs.relevance_score}/5] {obs.theme_tag} | {obs.sentiment}")
            print(f"    Segment: {obs.audience_segment}")
            print(f"    Insight: {obs.key_insight[:90]}...")

        time.sleep(0.3)  # gentle rate limiting

    # Write results
    if observations:
        writer.append(observations)
        print(f"\n{'='*60}")
        print(f"Wrote {len(observations)} observations to {TEST_CSV}")
        print(f"{'='*60}")
    else:
        print("\nNo observations met the relevance threshold.")

    # Summary
    print(f"\nSummary:")
    print(f"  Total posts:      {total}")
    print(f"  Relevant (≥{threshold}):   {len(observations)}")

    if observations:
        # Theme breakdown
        themes = {}
        for obs in observations:
            themes[obs.theme_tag] = themes.get(obs.theme_tag, 0) + 1
        print(f"\n  Theme breakdown:")
        for theme, count in sorted(themes.items(), key=lambda x: -x[1]):
            print(f"    {theme}: {count}")

        # Segment breakdown
        segments = {}
        for obs in observations:
            segments[obs.audience_segment] = segments.get(obs.audience_segment, 0) + 1
        print(f"\n  Segment breakdown:")
        for seg, count in sorted(segments.items(), key=lambda x: -x[1]):
            print(f"    {seg}: {count}")

    print(f"\nDone. Open {TEST_CSV} to review the output.")
    print(f"Run again to verify dedup (should skip all posts).")


if __name__ == "__main__":
    main()