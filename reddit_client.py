# reddit_client.py

import praw
from datetime import datetime, timedelta, timezone
from dataclasses import dataclass


@dataclass
class RedditPost:
    id: str
    subreddit: str
    title: str
    body: str
    url: str
    score: int
    num_comments: int
    created_utc: float
    is_comment: bool
    parent_title: str | None = None


class RedditClient:
    def __init__(self, client_id: str, client_secret: str, user_agent: str):
        self.reddit = praw.Reddit(
            client_id=client_id,
            client_secret=client_secret,
            user_agent=user_agent
        )

    def fetch_recent(
        self,
        subreddit_name: str,
        max_age_hours: int = 24,
        min_score: int = 3,
        max_posts: int = 50,
        fetch_comments: bool = False,
        min_text_length: int = 80
    ) -> list[RedditPost]:
        """Fetch recent posts (and optionally comments) from a subreddit."""
        subreddit = self.reddit.subreddit(subreddit_name)
        cutoff = datetime.now(timezone.utc) - timedelta(hours=max_age_hours)
        results = []

        for post in subreddit.new(limit=max_posts):
            created = datetime.fromtimestamp(post.created_utc, tz=timezone.utc)
            if created < cutoff:
                continue

            if (post.selftext
                and len(post.selftext) >= min_text_length
                and post.score >= min_score
                and not post.over_18):

                results.append(RedditPost(
                    id=post.id,
                    subreddit=subreddit_name,
                    title=post.title,
                    body=post.selftext[:3000],
                    url=f"https://reddit.com{post.permalink}",
                    score=post.score,
                    num_comments=post.num_comments,
                    created_utc=post.created_utc,
                    is_comment=False
                ))

            if fetch_comments and post.num_comments > 0:
                post.comments.replace_more(limit=0)
                for comment in post.comments[:10]:
                    if (hasattr(comment, 'body')
                        and len(comment.body) >= min_text_length
                        and comment.score >= min_score):

                        results.append(RedditPost(
                            id=comment.id,
                            subreddit=subreddit_name,
                            title="",
                            body=comment.body[:2000],
                            url=f"https://reddit.com{comment.permalink}",
                            score=comment.score,
                            num_comments=0,
                            created_utc=comment.created_utc,
                            is_comment=True,
                            parent_title=post.title
                        ))

        return results