# mock_data.py
#
# Realistic mock Reddit posts for testing the classifier, dedup, and output
# writer while waiting for Reddit API approval. These are fictional posts
# inspired by common themes in language learning subreddits.
#
# Usage:
#   from mock_data import MOCK_POSTS
#   for post in MOCK_POSTS:
#       obs = classifier.classify(post)

from reddit_client import RedditPost
import time

_now = time.time()

MOCK_POSTS = [
    # ── r/languagelearning ──────────────────────────────────────────────

    RedditPost(
        id="mock_ll_001",
        subreddit="languagelearning",
        title="I have 6 apps on my phone and I'm making zero progress",
        body=(
            "This is embarrassing to admit but I currently have Duolingo, Babbel, "
            "Busuu, Drops, Memrise, and Anki all installed. I open a different one "
            "every day depending on my mood and I've been doing this for 4 months. "
            "My Spanish is barely better than when I started. I think the problem is "
            "I keep resetting and doing beginner lessons in each app instead of "
            "pushing through the uncomfortable intermediate stuff in any single one. "
            "Has anyone else fallen into this trap? How did you break out of it?"
        ),
        url="https://reddit.com/r/languagelearning/comments/mock001",
        score=87,
        num_comments=34,
        created_utc=_now - 3600,
        is_comment=False,
    ),

    RedditPost(
        id="mock_ll_002",
        subreddit="languagelearning",
        title="Why do all apps stop being useful at B1?",
        body=(
            "I've noticed a pattern across every app I've tried: they're great for "
            "absolute beginners, okay for A2, and then basically useless once you hit "
            "B1. Duolingo's content gets repetitive, Babbel doesn't go deep enough, "
            "and Busuu's 'intermediate' content still feels like A2. The jump from "
            "guided app content to real native material (podcasts, books, TV) is "
            "enormous and nothing bridges that gap. I ended up cobbling together "
            "YouTube channels, graded readers, and Anki decks but it took me weeks "
            "to figure out a system that works. There has to be a better way."
        ),
        url="https://reddit.com/r/languagelearning/comments/mock002",
        score=214,
        num_comments=89,
        created_utc=_now - 7200,
        is_comment=False,
    ),

    RedditPost(
        id="mock_ll_003",
        subreddit="languagelearning",
        title="Spent $400 on language apps this year. Here's what actually worked.",
        body=(
            "I tracked every penny I spent on language learning this year for French. "
            "Duolingo Super: $80. Babbel annual: $84. Pimsleur monthly for 3 months: $60. "
            "iTalki tutors: ~$150. Assimil textbook: $30. Total: roughly $400. "
            "Honest assessment: iTalki was worth every cent. Assimil was great value. "
            "Duolingo kept me in a streak habit but I'm not sure it taught me much past A1. "
            "Babbel was okay but I stopped using it after 3 months. Pimsleur was good for "
            "pronunciation but too slow pacing-wise. If I could do it again I'd skip "
            "Duolingo and Babbel entirely and put that money into more tutor hours."
        ),
        url="https://reddit.com/r/languagelearning/comments/mock003",
        score=342,
        num_comments=127,
        created_utc=_now - 10800,
        is_comment=False,
    ),

    # Comment on mock_ll_002
    RedditPost(
        id="mock_ll_004",
        subreddit="languagelearning",
        title="",
        body=(
            "This is exactly my experience with German. I hit B1 and suddenly every "
            "app felt like a waste of time. What actually moved the needle was finding "
            "a podcast called Slow German that matched my level almost perfectly. "
            "The problem is finding that kind of level-matched content — I spent hours "
            "searching and most 'intermediate' resources were either way too easy or "
            "way too hard. Someone needs to build a tool that automatically matches you "
            "to content at your actual level."
        ),
        url="https://reddit.com/r/languagelearning/comments/mock002/comment001",
        score=45,
        num_comments=0,
        created_utc=_now - 6000,
        is_comment=True,
        parent_title="Why do all apps stop being useful at B1?",
    ),

    # ── r/LearnJapanese ─────────────────────────────────────────────────

    RedditPost(
        id="mock_jp_001",
        subreddit="LearnJapanese",
        title="2 years of Anki and Genki and I still can't read a manga page without looking up every other word",
        body=(
            "I've been studying Japanese seriously for 2 years. Finished Genki I and II, "
            "do my Anki reps every day (Core 2000 deck + kanji deck), and I still feel "
            "like I can't read anything real. I tried reading Yotsuba (supposedly the "
            "easiest manga) and I'm looking up words constantly. Native Twitter posts "
            "are incomprehensible. I know about 1800 vocabulary words according to Anki "
            "but it doesn't feel like it. The gap between textbook Japanese and real "
            "Japanese is insane. I don't know what I'm doing wrong or if this is just "
            "how long it takes."
        ),
        url="https://reddit.com/r/LearnJapanese/comments/mock_jp001",
        score=156,
        num_comments=72,
        created_utc=_now - 5400,
        is_comment=False,
    ),

    RedditPost(
        id="mock_jp_002",
        subreddit="LearnJapanese",
        title="My Anki setup has become a full-time job",
        body=(
            "I'm currently maintaining 4 separate Anki decks: Core 2K, a kanji recognition "
            "deck, a sentence mining deck from anime I watch, and a grammar deck. My daily "
            "reviews have ballooned to 250+ cards and it takes over an hour. I've tried "
            "suspending cards and adjusting intervals but the reviews just keep piling up. "
            "I spend more time doing flashcards than actually engaging with Japanese. "
            "I tried switching to FSRS from SM-2 which helped a bit but the fundamental "
            "problem is I have too many cards across too many decks and no way to "
            "prioritise what actually matters at my level. Has anyone found a good system "
            "for managing this?"
        ),
        url="https://reddit.com/r/LearnJapanese/comments/mock_jp002",
        score=93,
        num_comments=41,
        created_utc=_now - 14400,
        is_comment=False,
    ),

    RedditPost(
        id="mock_jp_003",
        subreddit="LearnJapanese",
        title="Just passed JLPT N3 after 18 months — here's what worked",
        body=(
            "Passed N3 in December and wanted to share what actually worked for me. "
            "Months 1-6: Genki I + Core 2K Anki deck. Months 6-12: Genki II + started "
            "sentence mining from NHK Easy News. Months 12-18: Dropped Genki, switched "
            "to Tobira, heavy immersion with Japanese YouTube and started reading simple "
            "novels with Yomichan. The single biggest unlock was sentence mining — taking "
            "sentences from content I actually wanted to read and putting them in Anki "
            "instead of memorising isolated words. Also, switching to FSRS made my reviews "
            "way more efficient. My vocab retention went from about 85% to 93%. "
            "Happy to answer any questions."
        ),
        url="https://reddit.com/r/LearnJapanese/comments/mock_jp003",
        score=278,
        num_comments=95,
        created_utc=_now - 18000,
        is_comment=False,
    ),

    # ── r/Anki ──────────────────────────────────────────────────────────

    RedditPost(
        id="mock_anki_001",
        subreddit="Anki",
        title="Is there any way to get Anki to automatically adjust difficulty based on my level?",
        body=(
            "I'm using a pre-made deck of 5000 Spanish words sorted by frequency. The "
            "problem is the deck doesn't know what I already know. I'm probably at a B1 "
            "level but the deck starts from absolute basics and I have to grind through "
            "hundreds of cards I already know before getting to new material. I tried the "
            "'reschedule' add-on but it didn't really help. What I want is something that "
            "can test me quickly and figure out my level, then start feeding me cards "
            "right at the edge of what I know. Like a placement test but for flashcards. "
            "Does anything like this exist?"
        ),
        url="https://reddit.com/r/Anki/comments/mock_anki001",
        score=67,
        num_comments=28,
        created_utc=_now - 9000,
        is_comment=False,
    ),

    RedditPost(
        id="mock_anki_002",
        subreddit="Anki",
        title="Anki's UI is actively hostile to new users",
        body=(
            "I recommended Anki to a friend who's learning Korean and she gave up after "
            "20 minutes. The desktop app looks like it was designed in 2005, the mobile "
            "app costs $25, syncing requires creating an account on a separate website, "
            "deck importing is confusing, and there's no onboarding whatsoever. I love "
            "Anki and it's the most powerful SRS tool out there but we need to stop "
            "pretending it's accessible. Every time someone asks 'what app should I use' "
            "and we say 'Anki' without warning them about the learning curve, we're "
            "setting them up to bounce off it. I wish there was something with Anki's "
            "algorithm but a modern interface that doesn't require a YouTube tutorial "
            "to get started."
        ),
        url="https://reddit.com/r/Anki/comments/mock_anki002",
        score=189,
        num_comments=76,
        created_utc=_now - 21600,
        is_comment=False,
    ),

    # Comment on Anki UI post
    RedditPost(
        id="mock_anki_003",
        subreddit="Anki",
        title="",
        body=(
            "Completely agree. I've been using Anki for 3 years and I still discover "
            "settings I didn't know existed. Last week I found out you can set different "
            "FSRS parameters per deck which would have saved me months of suboptimal "
            "reviews. The power is there but it's buried under layers of unintuitive UI. "
            "I tried switching to Mochi which looks much nicer but the SRS algorithm "
            "isn't as good and it doesn't support audio cards properly. So I'm stuck "
            "with Anki."
        ),
        url="https://reddit.com/r/Anki/comments/mock_anki002/comment001",
        score=52,
        num_comments=0,
        created_utc=_now - 20000,
        is_comment=True,
        parent_title="Anki's UI is actively hostile to new users",
    ),

    # ── r/Korean ────────────────────────────────────────────────────────

    RedditPost(
        id="mock_kr_001",
        subreddit="Korean",
        title="I can read Korean perfectly but I can't understand spoken Korean at all",
        body=(
            "I've been studying Korean for about a year, mostly through Talk To Me In "
            "Korean textbooks and Anki vocab decks. I can read Hangul fluently and "
            "understand most written Korean at my level. But when I try to watch Korean "
            "dramas without subtitles or listen to Korean podcasts, I understand maybe "
            "10% of what's being said. The speed, the contractions, the slang — it's "
            "like a completely different language from what's in my textbook. I know "
            "I need more listening practice but I can't find content that matches my "
            "reading level. Everything is either painfully slow textbook audio or "
            "full-speed native content with no middle ground."
        ),
        url="https://reddit.com/r/Korean/comments/mock_kr001",
        score=112,
        num_comments=38,
        created_utc=_now - 12000,
        is_comment=False,
    ),

    # ── r/Refold ────────────────────────────────────────────────────────

    RedditPost(
        id="mock_refold_001",
        subreddit="Refold",
        title="Refold says 'just immerse' but doesn't help you find the right content",
        body=(
            "I'm fully on board with the immersion approach and comprehensible input "
            "theory. The problem is practical: Refold's roadmap tells you to find "
            "'compelling comprehensible input' at your level but doesn't actually help "
            "you find it. I'm learning Mandarin and spent hours searching for content "
            "that's i+1 for my level. Most 'beginner' Chinese YouTube is either too "
            "easy (colours, numbers) or way too hard (native vlogs). There's a massive "
            "gap in the middle and no tool that helps you find where you are and what "
            "to consume next. I ended up making a spreadsheet of resources organised by "
            "difficulty but it took forever and it's probably wrong."
        ),
        url="https://reddit.com/r/Refold/comments/mock_refold001",
        score=76,
        num_comments=29,
        created_utc=_now - 16000,
        is_comment=False,
    ),

    RedditPost(
        id="mock_refold_002",
        subreddit="Refold",
        title="Sentence mining is great in theory, terrible in practice",
        body=(
            "The idea of sentence mining — finding i+1 sentences from native content "
            "and adding them to your SRS — is brilliant. The execution is painful. "
            "Here's my current workflow for Japanese: watch anime with JP subs, pause "
            "when I find a good sentence, screenshot it, open Anki, create a new card, "
            "type the sentence, add the reading, add the meaning, find audio from "
            "Forvo, and add it to the card. One card takes 3-5 minutes. By the time "
            "I've made 10 cards I've spent almost an hour and watched maybe 15 minutes "
            "of actual content. I know about Yomichan and mpv scripts but even with "
            "those tools the friction is enormous. Someone needs to make sentence mining "
            "as easy as pressing a single button."
        ),
        url="https://reddit.com/r/Refold/comments/mock_refold002",
        score=134,
        num_comments=52,
        created_utc=_now - 25000,
        is_comment=False,
    ),

    # ── r/ChineseLanguage ───────────────────────────────────────────────

    RedditPost(
        id="mock_cn_001",
        subreddit="ChineseLanguage",
        title="HSK 4 passed but my pronunciation is embarrassing",
        body=(
            "I passed HSK 4 last month which I'm proud of, but I had a humbling "
            "experience at a Chinese restaurant last week. I tried ordering in Mandarin "
            "and the waiter couldn't understand me at all. My tones are apparently way "
            "off despite getting good marks on the written exam. The problem is that "
            "every app I've used (HelloChinese, Duolingo, Pleco flashcards) focuses "
            "almost entirely on reading and writing. None of them seriously train "
            "pronunciation or give you real feedback on your tones. I've been studying "
            "for 2 years and nobody told me my tones were wrong until a native speaker "
            "heard me in person. I feel like I need to relearn everything from scratch."
        ),
        url="https://reddit.com/r/ChineseLanguage/comments/mock_cn001",
        score=98,
        num_comments=44,
        created_utc=_now - 28000,
        is_comment=False,
    ),

    # ── r/German ────────────────────────────────────────────────────────

    RedditPost(
        id="mock_de_001",
        subreddit="German",
        title="Moved to Berlin 6 months ago, still can't follow conversations",
        body=(
            "I studied German for a year before moving here using Duolingo, Nicos Weg, "
            "and some YouTube channels. I thought I was at a solid A2/B1 level. Reality "
            "check: I can barely follow a conversation at normal speed. People speak so "
            "much faster than any learning material prepared me for, they use tons of "
            "colloquialisms that aren't in any textbook, and the moment there's "
            "background noise I'm completely lost. My reading is fine — I can get through "
            "newspaper articles with a dictionary. But my listening and speaking are "
            "months behind my reading level and nothing I used before moving here "
            "prepared me for that gap. Starting to feel quite isolated honestly."
        ),
        url="https://reddit.com/r/German/comments/mock_de001",
        score=145,
        num_comments=63,
        created_utc=_now - 30000,
        is_comment=False,
    ),

    # ── r/French ────────────────────────────────────────────────────────

    RedditPost(
        id="mock_fr_001",
        subreddit="French",
        title="Is it just me or is every French learning resource designed for tourists?",
        body=(
            "I'm trying to learn French seriously — I want to eventually read literature "
            "and have deep conversations, not just order coffee. But every app and "
            "beginner textbook spends the first 3 months teaching you how to book a "
            "hotel room and ask for directions. I don't need survival French, I need "
            "a structured path from zero to actually fluent. Assimil is the closest "
            "thing I've found to what I want but it's still quite surface-level in the "
            "early stages. Meanwhile my Anki reviews are just isolated vocabulary with "
            "no context for how to actually use the words in sentences. I feel like I'm "
            "memorising a dictionary instead of learning a language."
        ),
        url="https://reddit.com/r/French/comments/mock_fr001",
        score=88,
        num_comments=31,
        created_utc=_now - 32000,
        is_comment=False,
    ),
]
