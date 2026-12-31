"""Compressed, content-hashed blog cover fixtures.

Nine 16:9 covers are 1200x675 WebP. The iPhone and WhatsApp covers keep
their native 3:2 ratio at 1200x800, with no letterbox or crop. All files
are under 200 KB. A matching JPEG of the same dimensions is stored
alongside each WebP for ``og:image``. Management commands attach the
WebP as the on-page cover and the JPEG as ``og_image`` under
content-hashed names, so the public URL changes, caches bust, and
IndexNow sees a filename change.
"""

from pathlib import Path

_DATA_DIR = Path(__file__).resolve().parent / 'tests_data' / 'blog'

# slug -> unversioned filename in tests_data/blog/
COVER_FILES = {
    'emoji-kitchen-on-pc': 'emoji-kitchen-on-pc-cover.webp',
    'emoji-kitchen-not-working': 'emoji-kitchen-not-working-cover.webp',
    'emoji-kitchen-samsung': 'emoji-kitchen-samsung-cover.webp',
    'emoji-kitchen-gboard': 'emoji-kitchen-gboard-cover.webp',
    'emoji-kitchen-iphone': 'emoji-kitchen-iphone-cover.webp',
    'emoji-kitchen-whatsapp': 'emoji-kitchen-whatsapp-cover.webp',
    'how-to-save-download-emoji-kitchen-stickers': (
        'how-to-save-download-emoji-kitchen-stickers-cover.webp'
    ),
    'emoji-kitchen-discord': 'emoji-kitchen-discord-cover.webp',
    'emoji-kitchen-google-messages': 'emoji-kitchen-google-messages-cover.webp',
    'emoji-kitchen-instagram': 'emoji-kitchen-instagram-cover.webp',
    'thanksgiving-emoji-combos': 'thanksgiving-emoji-combos-cover.webp',
    'emoji-kitchen-new-year': 'emoji-kitchen-new-year-cover.webp',
    'valentines-day-emoji-combos': 'valentines-day-emoji-combos-cover.webp',
    'thank-you-emoji-combos': 'thank-you-emoji-combos-cover.webp',
    'sorry-emoji-combos': 'sorry-emoji-combos-cover.webp',
    'congratulations-emoji-combos': 'congratulations-emoji-combos-cover.webp',
    'emoji-kitchen-google-docs': 'emoji-kitchen-google-docs-cover.webp',
    'emoji-kitchen-telegram': 'emoji-kitchen-telegram-cover.webp',
    'emoji-kitchen-snapchat': 'emoji-kitchen-snapchat-cover.webp',
    'emoji-kitchen-tiktok': 'emoji-kitchen-tiktok-cover.webp',
    'emoji-kitchen-messenger': 'emoji-kitchen-messenger-cover.webp',
    'emoji-kitchen-slack': 'emoji-kitchen-slack-cover.webp',
    'emoji-kitchen-gmail': 'emoji-kitchen-gmail-cover.webp',
    'emoji-kitchen-microsoft-teams': 'emoji-kitchen-microsoft-teams-cover.webp',
    'what-is-emoji-kitchen': 'what-is-emoji-kitchen-cover.webp',
    'how-to-combine-two-emojis': 'how-to-combine-two-emojis-cover.webp',
    'emoji-kitchen-vs-genmoji': 'emoji-kitchen-vs-genmoji-cover.webp',
    'emoji-kitchen-google-search': 'emoji-kitchen-google-search-cover.webp',
    'emoji-kitchen-on-ipad': 'emoji-kitchen-on-ipad-cover.webp',
    'emoji-kitchen-canva': 'emoji-kitchen-canva-cover.webp',
    'emoji-kitchen-christmas': 'emoji-kitchen-christmas-cover.webp',
    'birthday-emoji-combos': 'birthday-emoji-combos-cover.webp',
    'good-night-emoji-combos': 'good-night-emoji-combos-cover.webp',
    'good-morning-emoji-combos': 'good-morning-emoji-combos-cover.webp',
    'get-well-soon-emoji-combos': 'get-well-soon-emoji-combos-cover.webp',
    'good-luck-emoji-combos': 'good-luck-emoji-combos-cover.webp',
    'miss-you-emoji-combos': 'miss-you-emoji-combos-cover.webp',
}

# Native pixel size of the original artwork, used to keep aspect ratio.
COVER_SOURCE_SIZE = {
    'emoji-kitchen-on-pc': (1672, 941),
    'emoji-kitchen-not-working': (1672, 941),
    'emoji-kitchen-samsung': (1672, 941),
    'emoji-kitchen-gboard': (1672, 941),
    'how-to-save-download-emoji-kitchen-stickers': (1672, 941),
    'emoji-kitchen-discord': (1672, 941),
    'emoji-kitchen-google-messages': (1672, 941),
    'emoji-kitchen-instagram': (1672, 941),
    'thanksgiving-emoji-combos': (1672, 941),
    'emoji-kitchen-new-year': (1672, 941),
    'valentines-day-emoji-combos': (1672, 941),
    'thank-you-emoji-combos': (1672, 941),
    'sorry-emoji-combos': (1672, 941),
    'congratulations-emoji-combos': (1672, 941),
    'emoji-kitchen-google-docs': (1672, 941),
    'emoji-kitchen-telegram': (1672, 941),
    'emoji-kitchen-snapchat': (1672, 941),
    'emoji-kitchen-tiktok': (1672, 941),
    'emoji-kitchen-messenger': (1672, 941),
    'emoji-kitchen-slack': (1672, 941),
    'emoji-kitchen-gmail': (1672, 941),
    'emoji-kitchen-microsoft-teams': (1672, 941),
    'what-is-emoji-kitchen': (1672, 941),
    'how-to-combine-two-emojis': (1672, 941),
    'emoji-kitchen-vs-genmoji': (1672, 941),
    'emoji-kitchen-google-search': (1672, 941),
    'emoji-kitchen-on-ipad': (1672, 941),
    'emoji-kitchen-canva': (1672, 941),
    'emoji-kitchen-christmas': (1200, 675),
    'birthday-emoji-combos': (1200, 675),
    'good-night-emoji-combos': (1200, 675),
    'good-morning-emoji-combos': (1200, 675),
    'get-well-soon-emoji-combos': (1200, 675),
    'good-luck-emoji-combos': (1200, 675),
    'miss-you-emoji-combos': (1200, 675),
    'emoji-kitchen-iphone': (1536, 1024),
    'emoji-kitchen-whatsapp': (1536, 1024),
}

MAX_COVER_BYTES = 200 * 1024
COVER_LONG_EDGE = 1200
COVER_ASPECT_TOLERANCE = 0.01


def cover_path(slug):
    return _DATA_DIR / COVER_FILES[slug]


def cover_filename(slug):
    return COVER_FILES[slug]


def cover_bytes(slug):
    return cover_path(slug).read_bytes()


def og_filename(slug):
    return Path(COVER_FILES[slug]).with_suffix('.jpg').name


def og_path(slug):
    return _DATA_DIR / og_filename(slug)


def og_bytes(slug):
    return og_path(slug).read_bytes()


def expected_cover_size(slug):
    """Return (width, height) with long edge 1200, aspect matching the source."""
    src_w, src_h = COVER_SOURCE_SIZE[slug]
    if src_w >= src_h:
        width = COVER_LONG_EDGE
        height = round(COVER_LONG_EDGE * src_h / src_w)
    else:
        height = COVER_LONG_EDGE
        width = round(COVER_LONG_EDGE * src_w / src_h)
    return width, height
