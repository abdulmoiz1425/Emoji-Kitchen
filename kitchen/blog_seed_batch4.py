"""Content and metadata for Batch 4 blog posts (2026-12-31).

HTML fixtures and cover images live in tests_data/blog/. The management command
`seed_blog_batch4` creates or updates all seven BlogPost rows and attaches each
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


BATCH4_POSTS = (
    _post(
        'emoji-kitchen-christmas',
        title='How to Make Christmas Wishes With Emoji Kitchen Mashups',
        seo_title='Christmas Wishes With Emoji Kitchen: How to Make Holiday Mashups',
        seo_description=(
            'Make Christmas wishes with Emoji Kitchen mashups. Try gift, snowman, and cookie pairs, '
            'then save and share the holiday stickers in texts and chats.'
        ),
        focus_keyword_title='christmas wishes emoji kitchen',
        focus_keyword_description='christmas wishes emoji kitchen',
        seo_keywords=(
            'christmas wishes emoji kitchen, holiday emoji mashups, christmas emoji kitchen, '
            'how to make christmas mashups, festive emoji stickers'
        ),
    ),
    _post(
        'birthday-emoji-combos',
        title='Happy Birthday Wishes With Emoji Kitchen Mashups',
        seo_title='Happy Birthday Wishes: How to Make Emoji Kitchen Mashups',
        seo_description=(
            'Write happy birthday wishes with Emoji Kitchen mashups for friends, family, partners, '
            'and coworkers. Make, save, and send a birthday sticker.'
        ),
        focus_keyword_title='happy birthday wishes emoji kitchen',
        focus_keyword_description='happy birthday wishes',
        seo_keywords=(
            'happy birthday wishes, birthday emoji kitchen mashups, birthday mashup stickers, '
            'how to make birthday mashups, birthday message ideas'
        ),
    ),
    _post(
        'good-night-emoji-combos',
        title='Good Night Emoji Combos for Sweet Bedtime Texts',
        seo_title='Good Night Emoji Combos: Sweet Emoji Kitchen Mashups for Bedtime Texts',
        seo_description=(
            'Sweet, cute, and funny good night emoji combos to try in Emoji Kitchen. Make sleepy '
            'mashups for your partner, friends, and family, then save and send them.'
        ),
        focus_keyword_title='good night emoji combos',
        focus_keyword_description='good night emoji combos',
        seo_keywords=(
            'good night emoji combos, good night emoji kitchen, bedtime emoji mashups, '
            'sweet dreams emoji stickers, good night texts'
        ),
    ),
    _post(
        'good-morning-emoji-combos',
        title='Good Morning Emoji Combos for Cute Wake-Up Texts',
        seo_title='Good Morning Emoji Combos: Cute Emoji Kitchen Mashups to Start the Day',
        seo_description=(
            'Cute, funny, and sweet good morning emoji combos to try in Emoji Kitchen. Make sunny '
            'mashups for your partner, friends, and family, then save and send.'
        ),
        focus_keyword_title='good morning emoji combos',
        focus_keyword_description='good morning emoji combos',
        seo_keywords=(
            'good morning emoji combos, good morning emoji kitchen, morning emoji mashups, '
            'cute good morning stickers, wake up texts'
        ),
    ),
    _post(
        'get-well-soon-emoji-combos',
        title='Get Well Soon Emoji Combos to Send a Little Comfort',
        seo_title='Get Well Soon Emoji Combos: Emoji Kitchen Mashups to Cheer Someone Up',
        seo_description=(
            'Sweet get well soon emoji combos to try in Emoji Kitchen for colds, flu, recovery, '
            'and tough days. Make a caring mashup, save it, and send it in seconds.'
        ),
        focus_keyword_title='get well soon emoji combos',
        focus_keyword_description='get well soon emoji combos',
        seo_keywords=(
            'get well soon emoji combos, get well soon emoji kitchen, feel better emoji mashups, '
            'get well soon stickers, comfort emoji combos'
        ),
    ),
    _post(
        'good-luck-emoji-combos',
        title="Good Luck Emoji Combos to Send Before Someone's Big Moment",
        seo_title='Good Luck Emoji Combos: Mashups for Exams, Interviews, and Big Days',
        seo_description=(
            'Fun good luck emoji combos to try in Emoji Kitchen for exams, job interviews, games, '
            'and new beginnings. Make a lucky mashup, save it, and send it in seconds.'
        ),
        focus_keyword_title='good luck emoji combos',
        focus_keyword_description='good luck emoji combos',
        seo_keywords=(
            'good luck emoji combos, good luck emoji kitchen, lucky emoji mashups, '
            'good luck stickers, exam good luck emoji'
        ),
    ),
    _post(
        'miss-you-emoji-combos',
        title='How to Make a Miss You Sticker for Someone Far Away',
        seo_title='Miss You Stickers for Long-Distance Texts | Emoji Kitchen Guide',
        seo_description=(
            'Make a miss you sticker with Emoji Kitchen for partners, best friends, and family far away. '
            'Long-distance mashup ideas, plus how to save and send them.'
        ),
        focus_keyword_title='miss you stickers',
        focus_keyword_description='miss you stickers long distance',
        seo_keywords=(
            'miss you stickers, long distance miss you, miss you emoji kitchen, '
            'miss you mashups, miss you sticker ideas'
        ),
    ),
)

BATCH4_SLUGS = tuple(p['slug'] for p in BATCH4_POSTS)
