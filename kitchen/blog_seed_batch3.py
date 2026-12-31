"""Content and metadata for Batch 3 blog posts (2026-12-31).

HTML fixtures and cover images live in tests_data/blog/. The management command
`seed_blog_batch3` creates or updates all six BlogPost rows and attaches each
post's content-hashed WebP cover and JPEG og:image; nothing is written unless
`--apply` is passed.
"""
from pathlib import Path

_DATA_DIR = Path(__file__).resolve().parent / 'tests_data' / 'blog'


def _post(
    slug,
    *,
    title,
    seo_title,
    seo_description,
    focus_keyword_title,
    focus_keyword_description,
    seo_keywords,
):
    assert len(seo_title) <= 70, f'{slug} seo_title too long: {len(seo_title)}'
    assert len(seo_description) <= 160, f'{slug} seo_description too long: {len(seo_description)}'
    return {
        'slug': slug,
        'fields': {
            'title': title,
            'excerpt': seo_description,
            'seo_title': seo_title,
            'seo_description': seo_description,
            'focus_keyword_title': focus_keyword_title,
            'focus_keyword_description': focus_keyword_description,
            'seo_keywords': seo_keywords,
            'og_title': seo_title,
            'og_description': seo_description,
            'canonical_url': f'https://emojikitchenhub.com/blog/{slug}/',
        },
        'content_path': _DATA_DIR / f'{slug}.html',
        'cover_filename': f'{slug}-cover.webp',
        'cover_path': _DATA_DIR / f'{slug}-cover.webp',
        'og_filename': f'{slug}-cover.jpg',
        'og_path': _DATA_DIR / f'{slug}-cover.jpg',
    }


BATCH3_POSTS = (
    _post(
        'what-is-emoji-kitchen',
        title="What Is Emoji Kitchen? A Beginner's Guide to Emoji Mashups",
        seo_title="What Is Emoji Kitchen? How Emoji Mashups Work (Beginner's Guide)",
        seo_description=(
            "What is Emoji Kitchen? Learn how Google's emoji mashups work, where you can use them "
            "on Android, iPhone, and PC, and how to make and share your own."
        ),
        focus_keyword_title='what is emoji kitchen',
        focus_keyword_description='what is emoji kitchen',
        seo_keywords=(
            'what is emoji kitchen, emoji kitchen meaning, how emoji mashups work, '
            'emoji kitchen beginner guide, emoji mashup explained'
        ),
    ),
    _post(
        'how-to-combine-two-emojis',
        title='How to Combine Two Emojis Into One',
        seo_title="How to Combine Two Emojis: A Beginner's Sticker Guide",
        seo_description=(
            'Learn how to combine two emojis into one custom sticker with Emoji Kitchen '
            'on iPhone, Android, or a computer. Step-by-step guide, pair ideas, and quick fixes.'
        ),
        focus_keyword_title='how to combine two emojis',
        focus_keyword_description='how to combine two emojis',
        seo_keywords=(
            'how to combine two emojis, combine two emojis into one, emoji mashup guide, '
            'combine emojis iphone, combine emojis android'
        ),
    ),
    _post(
        'emoji-kitchen-vs-genmoji',
        title="Emoji Kitchen vs Genmoji: What's the Difference?",
        seo_title="Emoji Kitchen vs Genmoji: What's the Difference?",
        seo_description=(
            "Emoji Kitchen vs Genmoji explained: how Google's emoji mashups and Apple's AI-made emoji differ, "
            'where each works, and how to use mashups on any phone.'
        ),
        focus_keyword_title='emoji kitchen vs genmoji',
        focus_keyword_description='emoji kitchen vs genmoji',
        seo_keywords=(
            'emoji kitchen vs genmoji, genmoji vs emoji kitchen, apple genmoji, '
            'emoji kitchen iphone, emoji mashup vs genmoji'
        ),
    ),
    _post(
        'emoji-kitchen-google-search',
        title='How to Use Emoji Kitchen in Google Search',
        seo_title='How to Use Emoji Kitchen in Google Search (No App Needed)',
        seo_description=(
            'Make Emoji Kitchen mashups right in Google Search on your phone or computer. '
            "Learn how to find the mixer, copy your sticker, and fix it when it won't show."
        ),
        focus_keyword_title='emoji kitchen google search',
        focus_keyword_description='emoji kitchen google search',
        seo_keywords=(
            'emoji kitchen google search, emoji kitchen in google, google emoji kitchen, '
            'emoji kitchen search, google emoji mixer'
        ),
    ),
    _post(
        'emoji-kitchen-on-ipad',
        title='How to Use Emoji Kitchen on iPad',
        seo_title='How to Use Emoji Kitchen on iPad (iMessage, Notes & Split View Guide)',
        seo_description=(
            'Use Emoji Kitchen on iPad in Safari or Chrome. Mix two emojis, save transparent PNG stickers, '
            'and paste them into iMessage, Notes, Freeform, and GoodNotes.'
        ),
        focus_keyword_title='emoji kitchen on ipad',
        focus_keyword_description='emoji kitchen on ipad',
        seo_keywords=(
            'emoji kitchen on ipad, emoji kitchen ipad, emoji mashup ipad, '
            'ipad emoji stickers, emoji kitchen safari ipad'
        ),
    ),
    _post(
        'emoji-kitchen-canva',
        title='How to Use Emoji Kitchen in Canva',
        seo_title='How to Use Emoji Kitchen in Canva (Step-by-Step Guide)',
        seo_description=(
            'Use Emoji Kitchen in Canva on desktop and mobile. Combine two emojis, download '
            'transparent PNG stickers, and add them to Canva designs.'
        ),
        focus_keyword_title='emoji kitchen canva',
        focus_keyword_description='emoji kitchen canva',
        seo_keywords=(
            'emoji kitchen canva, emoji kitchen in canva, add emoji kitchen stickers to canva, '
            'custom emoji png canva, emoji mashup canva'
        ),
    ),
)

BATCH3_SLUGS = tuple(p['slug'] for p in BATCH3_POSTS)
