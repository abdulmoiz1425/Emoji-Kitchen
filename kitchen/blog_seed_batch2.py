"""Content and metadata for Batch 2 platform blog posts (2026-12-31).

HTML fixtures and cover images live in tests_data/blog/. The management command
`seed_blog_batch2` creates or updates all seven BlogPost rows and attaches each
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


BATCH2_POSTS = (
    _post(
        'emoji-kitchen-telegram',
        title='How to Use Emoji Kitchen Stickers on Telegram',
        seo_title='How to Use Emoji Kitchen Stickers on Telegram (Chats & Sticker Packs)',
        seo_description=(
            'Send Emoji Kitchen mashups on Telegram from Android, iPhone, or desktop, '
            'and turn your favorites into your own Telegram sticker pack. Free, step-by-step guide.'
        ),
        focus_keyword_title='emoji kitchen telegram',
        focus_keyword_description='emoji kitchen telegram',
        seo_keywords=(
            'emoji kitchen telegram, emoji kitchen stickers telegram, '
            'how to send emoji kitchen on telegram, emoji kitchen telegram sticker pack, '
            'make telegram stickers from emoji, emoji mashup telegram'
        ),
    ),
    _post(
        'emoji-kitchen-snapchat',
        title='How to Use Emoji Kitchen on Snapchat',
        seo_title='How to Use Emoji Kitchen on Snapchat (Chats, Snaps & Stories)',
        seo_description=(
            'Send Emoji Kitchen mashups on Snapchat from iPhone or Android. '
            'Share them in chats, add them to Snaps and Stories, and fix common problems. Free guide.'
        ),
        focus_keyword_title='emoji kitchen snapchat',
        focus_keyword_description='emoji kitchen snapchat',
        seo_keywords=(
            'emoji kitchen snapchat, emoji kitchen stickers snapchat, '
            'how to send emoji kitchen on snapchat, emoji mashup snapchat, '
            'emoji kitchen snapchat story, custom emoji stickers snapchat'
        ),
    ),
    _post(
        'emoji-kitchen-tiktok',
        title='How to Use Emoji Kitchen on TikTok',
        seo_title='How to Use Emoji Kitchen on TikTok (Videos, Photo Posts & Profile)',
        seo_description=(
            'Add Emoji Kitchen mashups to TikTok videos, photo posts, and your profile picture. '
            'Easy steps for iPhone and Android, creative ideas, and quick fixes.'
        ),
        focus_keyword_title='emoji kitchen tiktok',
        focus_keyword_description='emoji kitchen tiktok',
        seo_keywords=(
            'emoji kitchen tiktok, emoji mashup tiktok, emoji kitchen stickers tiktok, '
            'add custom sticker tiktok, tiktok emoji overlay, emoji kitchen profile picture'
        ),
    ),
    _post(
        'emoji-kitchen-messenger',
        title='How to Use Emoji Kitchen on Facebook Messenger',
        seo_title='Emoji Kitchen on Facebook Messenger: iPhone, Android & Desktop',
        seo_description=(
            'Send Emoji Kitchen mashups in Facebook Messenger chats on iPhone, Android, and desktop. '
            "Simple steps, group chat ideas, and fixes when stickers won't send."
        ),
        focus_keyword_title='emoji kitchen messenger',
        focus_keyword_description='emoji kitchen messenger',
        seo_keywords=(
            'emoji kitchen messenger, emoji kitchen facebook messenger, emoji mashup messenger, '
            'send emoji kitchen stickers messenger, custom stickers facebook messenger'
        ),
    ),
    _post(
        'emoji-kitchen-slack',
        title='How to Use Emoji Kitchen in Slack',
        seo_title='How to Use Emoji Kitchen in Slack (Custom Emoji & Stickers)',
        seo_description=(
            'Turn Emoji Kitchen mashups into custom Slack emoji or share them as images in channels and DMs. '
            'Simple steps for desktop and mobile, plus quick fixes.'
        ),
        focus_keyword_title='emoji kitchen slack',
        focus_keyword_description='emoji kitchen slack',
        seo_keywords=(
            'emoji kitchen slack, emoji kitchen slack emoji, custom slack emoji, '
            'add emoji to slack, emoji mashup slack, slack custom emoji maker'
        ),
    ),
    _post(
        'emoji-kitchen-gmail',
        title='How to Send Emoji Kitchen Mashups in Gmail and Email',
        seo_title='How to Send Emoji Kitchen Mashups in Gmail and Email (Phone & Desktop)',
        seo_description=(
            'Add Emoji Kitchen mashups to Gmail, Outlook, and Apple Mail on iPhone, Android, and desktop. '
            'Easy steps for inline images, attachments, and email signatures.'
        ),
        focus_keyword_title='emoji kitchen gmail',
        focus_keyword_description='emoji kitchen gmail',
        seo_keywords=(
            'emoji kitchen gmail, emoji kitchen email, send emoji kitchen stickers in email, '
            'emoji mashup gmail, emoji kitchen outlook, emoji kitchen apple mail'
        ),
    ),
    _post(
        'emoji-kitchen-microsoft-teams',
        title='How to Use Emoji Kitchen in Microsoft Teams',
        seo_title='How to Use Emoji Kitchen in Microsoft Teams (Desktop, Web & Mobile)',
        seo_description=(
            'Use Emoji Kitchen in Microsoft Teams on Windows, Mac, web, and mobile. '
            'Mix two emojis, save a transparent PNG, and paste it into Teams chats and channels.'
        ),
        focus_keyword_title='emoji kitchen microsoft teams',
        focus_keyword_description='emoji kitchen microsoft teams',
        seo_keywords=(
            'emoji kitchen microsoft teams, how to use emoji kitchen in microsoft teams, '
            'emoji kitchen in teams, send emoji kitchen stickers in microsoft teams, '
            'custom emoji stickers microsoft teams'
        ),
    ),
)

BATCH2_SLUGS = tuple(p['slug'] for p in BATCH2_POSTS)
