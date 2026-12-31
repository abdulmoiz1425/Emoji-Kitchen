"""Content for the rewritten iPhone blog post seed command.

Rewritten HTML lives in tests_data/blog/emoji-kitchen-iphone-rewrite.html.
The legacy fixture emoji-kitchen-iphone.html remains for update_blog_posts tests. The management
command updates the existing BlogPost row for slug emoji-kitchen-iphone;
nothing is written unless --apply. Cover image is left unchanged.
"""
from pathlib import Path

SLUG = 'emoji-kitchen-iphone'

FIELDS = {
    'title': 'How to Use Emoji Kitchen on iPhone (Safari, iMessage and WhatsApp)',
    'excerpt': (
        'Use Emoji Kitchen on iPhone in Safari: mix two emojis, save the sticker to Photos, and send it in iMessage or WhatsApp. No app install needed.'
    ),
    'seo_title': 'Emoji Kitchen on iPhone: How to Mix Emojis (No App Needed)',
    'seo_description': (
        'Use Emoji Kitchen on iPhone in Safari: mix two emojis, save the sticker to Photos, and send it in iMessage or WhatsApp. No app install needed.'
    ),
    'focus_keyword_title': 'emoji kitchen iphone',
    'focus_keyword_description': 'emoji kitchen iphone browser',
    'seo_keywords': 'emoji kitchen iphone, emoji mashup iphone, emoji stickers safari',
    'og_title': 'Emoji Kitchen on iPhone: How to Mix Emojis (No App Needed)',
    'og_description': (
        'Browser workflow for sticker-style mashups on iPhone: pick two emojis, preview, '
        'then copy or download. Unofficial fan-made guide.'
    ),
}

_DATA_DIR = Path(__file__).resolve().parent / 'tests_data' / 'blog'
CONTENT_PATH = _DATA_DIR / f'{SLUG}-rewrite.html'


def content_html():
    return CONTENT_PATH.read_text(encoding='utf-8')
