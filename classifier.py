# classifier.py

import json
import anthropic
from datetime import datetime, timezone
from dataclasses import dataclass


@dataclass
class Observation:
    date: str
    platform: str
    community: str
    url: str
    key_insight: str
    audience_segment: str
    theme_tag: str
    sentiment: str
    insight_type: str
    relevance_score: int
    tools_mentioned: list[str]
    notes: str


CLASSIFICATION_PROMPT = """You are analysing a Reddit post from a language learning community for user research purposes. Your job is to extract structured insights.

POST DETAILS:
- Subreddit: r/{subreddit}
- Title: {title}
- Body: {body}
- Score: {score}
- Comment count: {num_comments}

Analyse this post and respond with ONLY a JSON object (no markdown, no preamble):

{{
  "relevant": true/false,
  "relevance_score": 1-5,
  "key_insight": "One or two sentence summary of the core insight. Use the poster's perspective. Be specific, not generic.",
  "audience_segment": "Self-Learner | Expat | Heritage Learner | Student | Professional | Polyglot | Teacher/Tutor | Unknown",
  "theme_tag": "Progression confusion | Fragmented tooling | Level-appropriate content | Difficulty calibration | Tool fatigue | Tool switching | Skill imbalance | Pacing / relevance | Engagement / boredom | Pronunciation | Writing practice | Grammar confusion | Motivation / dropout | Price / value | UI/UX complaint | Feature request | Placement / entry point | Methodology debate | Success story | Other",
  "sentiment": "Frustrated | Confused | Urgent | Mixed | Positive | Excited | Determined | Resigned | Neutral",
  "insight_type": "Pain point | Unmet need | Workflow insight | Tool preference | Feature request | Methodology insight | Success pattern | Dropout trigger | Pricing signal | Other",
  "tools_mentioned": ["list", "of", "tools", "mentioned"],
  "notes": "Any additional context worth noting for the researcher. Keep brief."
}}

Rules:
- Set "relevant" to false if the post is not about language learning methods, tools, frustrations, or workflows (e.g., memes, simple translation requests, grammar questions with no tool/method context)
- "relevance_score": 5 = directly describes a pain point, workflow, or tool opinion; 1 = tangentially related
- "key_insight" should be specific enough to be useful on its own without reading the original post
- Infer "audience_segment" from context clues (mentions of work, school, family, etc.). Use "Unknown" if genuinely unclear.
- Choose the single best "theme_tag". If multiple apply, pick the primary one and note others in "notes".
- "Pronunciation" = post is primarily about pronunciation, tone, or accent problems. "Skill imbalance" = gap between different skills (e.g. reading vs listening) where pronunciation isn't the main focus.
"""

COMMENT_PROMPT = """You are analysing a Reddit comment from a language learning community.

CONTEXT:
- Subreddit: r/{subreddit}
- Parent post title: {post_title}
- Comment: {comment_body}
- Score: {comment_score}

Analyse this comment and respond with ONLY a JSON object (no markdown, no preamble):

{{
  "relevant": true/false,
  "relevance_score": 1-5,
  "key_insight": "One or two sentence summary of the core insight.",
  "audience_segment": "Self-Learner | Expat | Heritage Learner | Student | Professional | Polyglot | Teacher/Tutor | Unknown",
  "theme_tag": "Progression confusion | Fragmented tooling | Level-appropriate content | Difficulty calibration | Tool fatigue | Tool switching | Skill imbalance | Pacing / relevance | Engagement / boredom | Pronunciation | Writing practice | Grammar confusion | Motivation / dropout | Price / value | UI/UX complaint | Feature request | Placement / entry point | Methodology debate | Success story | Other",
  "sentiment": "Frustrated | Confused | Urgent | Mixed | Positive | Excited | Determined | Resigned | Neutral",
  "insight_type": "Pain point | Unmet need | Workflow insight | Tool preference | Feature request | Methodology insight | Success pattern | Dropout trigger | Pricing signal | Other",
  "tools_mentioned": ["list", "of", "tools", "mentioned"],
  "notes": "Any additional context. Keep brief."
}}

Additional rule:
- Comments are often more candid and specific than posts. Pay attention to personal anecdotes, tool-switching stories, and specific frustrations.
"""


class Classifier:
    def __init__(self, api_key: str, model: str = "claude-sonnet-4-5-20250514"):
        self.client = anthropic.Anthropic(api_key=api_key)
        self.model = model

    def classify(self, post) -> Observation | None:
        """Classify a Reddit post and return an Observation, or None if irrelevant."""

        if post.is_comment:
            prompt = COMMENT_PROMPT.format(
                subreddit=post.subreddit,
                post_title=post.parent_title,
                comment_body=post.body,
                comment_score=post.score
            )
        else:
            prompt = CLASSIFICATION_PROMPT.format(
                subreddit=post.subreddit,
                title=post.title,
                body=post.body,
                score=post.score,
                num_comments=post.num_comments
            )

        try:
            response = self.client.messages.create(
                model=self.model,
                max_tokens=500,
                messages=[{"role": "user", "content": prompt}]
            )

            text = response.content[0].text.strip()
            text = text.removeprefix("```json").removeprefix("```").removesuffix("```").strip()
            data = json.loads(text)
        except (json.JSONDecodeError, IndexError, Exception) as e:
            print(f"  Classification error: {e}")
            return None

        if not data.get("relevant", False):
            return None

        return Observation(
            date=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
            platform="Reddit",
            community=f"r/{post.subreddit}",
            url=post.url,
            key_insight=data.get("key_insight", ""),
            audience_segment=data.get("audience_segment", "Unknown"),
            theme_tag=data.get("theme_tag", "Other"),
            sentiment=data.get("sentiment", "Neutral"),
            insight_type=data.get("insight_type", "Other"),
            relevance_score=data.get("relevance_score", 1),
            tools_mentioned=data.get("tools_mentioned", []),
            notes=data.get("notes", "")
        )