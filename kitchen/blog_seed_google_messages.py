"""Content for the emoji-kitchen-google-messages blog post seed command.

HTML and the featured cover live in tests_data/blog/. The management command
creates or updates the BlogPost row and appends inbound links on related posts;
nothing is written unless --apply.
"""
from pathlib import Path

SLUG = 'emoji-kitchen-google-messages'

# Spec 2026-11-24: snippet leads with the outcome; the H1 (title) stays as it was.
SNIPPET_TITLE = 'Emoji Kitchen in Google Messages: Send Mashups & Fix Issues'
SNIPPET = (
    'Send Emoji Kitchen stickers in Google Messages in seconds: tap a Gboard '
    'suggestion or attach a saved mashup. Fixes for missing or blurry stickers too.'
)

FIELDS = {
    'title': 'How to Use Emoji Kitchen in Google Messages (Android Guide)',
    'excerpt': SNIPPET,
    'seo_title': SNIPPET_TITLE,
    'seo_description': SNIPPET,
    'focus_keyword_title': 'emoji kitchen google messages',
    'focus_keyword_description': 'emoji kitchen google messages',
    'seo_keywords': (
        'emoji kitchen google messages, emoji kitchen in messages app, '
        'emoji mashup google messages, gboard emoji kitchen messages, '
        'emoji kitchen stickers text message, '
        'emoji kitchen not showing in google messages, '
        'how to use emoji kitchen in google messages'
    ),
    'og_title': SNIPPET_TITLE,
    'og_description': SNIPPET,
    'canonical_url': 'https://emojikitchenhub.com/blog/emoji-kitchen-google-messages/',
}

# Related posts that should link back to this Google Messages guide.
INBOUND_SLUGS = (
    'emoji-kitchen-gboard',
    'how-to-save-download-emoji-kitchen-stickers',
    'emoji-kitchen-not-working',
    'emoji-kitchen-samsung',
)

INBOUND_MARKER = f'/blog/{SLUG}/'

INBOUND_HTML = (
    '<p><span style="font-size:13pt"><span style="font-family:Arial,sans-serif">'
    '<span style="color:#000000">Sending mashups in a text? See how to '
    f'<a href="{INBOUND_MARKER}">use Emoji Kitchen in Google Messages</a>.'
    '</span></span></span></p>'
)

_DATA_DIR = Path(__file__).resolve().parent / 'tests_data' / 'blog'
CONTENT_PATH = _DATA_DIR / f'{SLUG}.html'
COVER_FILENAME = f'{SLUG}-cover.webp'
COVER_PATH = _DATA_DIR / COVER_FILENAME


def content_html():
    return CONTENT_PATH.read_text(encoding='utf-8')


def cover_bytes():
    return COVER_PATH.read_bytes()
