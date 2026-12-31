"""Content and metadata for Batch 1 blog posts (2026-12-31).

HTML fixtures and cover images live in tests_data/blog/. The management command
`seed_blog_batch1` creates or updates all six BlogPost rows and attaches each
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


BATCH1_POSTS = (
    _post(
        'emoji-kitchen-new-year',
        title="New Year's Emoji Kitchen Ideas: Mashups to Ring In the New Year",
        seo_title="New Year's Emoji Kitchen Ideas: Mashups for the New Year",
        seo_description=(
            "New Year's Emoji Kitchen mashup ideas: party, clock, sparkle, and toast pairs "
            "to try, plus how to save and share them in midnight texts and group chats."
        ),
        focus_keyword_title='emoji kitchen new year',
        focus_keyword_description='new year emoji kitchen mashup',
        seo_keywords=(
            'emoji kitchen new year, new year emoji mashup, new years eve emoji kitchen, '
            'happy new year emoji stickers, party emoji kitchen combinations, new year emoji combinations'
        ),
    ),
    _post(
        'valentines-day-emoji-combos',
        title="Valentine's Day Emoji Kitchen Combos to Send Your Valentine",
        seo_title="Valentine's Day Emoji Kitchen Combos: Cute Mashups to Send",
        seo_description=(
            "Cute Valentine's Day Emoji Kitchen mashup ideas for partners, friends, and "
            "Galentine's. Make, save, and send love emoji combos in texts, cards, and stories."
        ),
        focus_keyword_title="valentine's day emoji kitchen",
        focus_keyword_description="valentine's day emoji kitchen mashup",
        seo_keywords=(
            'valentine emoji kitchen, love emoji mashup, cute valentine emoji, '
            "galentine's day emoji, heart emoji combos, emoji kitchen love stickers"
        ),
    ),
    _post(
        'thank-you-emoji-combos',
        title='Thank You Emoji Combos: Cute Emoji Kitchen Mashups to Say Thanks',
        seo_title='Thank You Emoji Combos: Cute Emoji Kitchen Mashups',
        seo_description=(
            'Sweet, funny, and polite thank you emoji combos to try in Emoji Kitchen. '
            'Make grateful mashups for friends, family, coworkers, and gifts, then save and send.'
        ),
        focus_keyword_title='thank you emoji combos',
        focus_keyword_description='thank you emoji combos',
        seo_keywords=(
            'thank you emoji combos, thank you emoji kitchen, thank you emoji mashup, '
            'grateful emoji combos, thanks emoji copy and paste, gift thank you emoji'
        ),
    ),
    _post(
        'sorry-emoji-combos',
        title="Sorry Emoji Combos: Cute Emoji Kitchen Mashups to Say I'm Sorry",
        seo_title="Sorry Emoji Combos: Cute Emoji Kitchen Apology Mashups",
        seo_description=(
            'Sweet, funny, and sincere sorry emoji combos to try in Emoji Kitchen. '
            'Make apology mashups for friends, partners, family, and coworkers, then save and send.'
        ),
        focus_keyword_title='sorry emoji combos',
        focus_keyword_description='sorry emoji combos',
        seo_keywords=(
            "sorry emoji combos, sorry emoji kitchen, apology emoji combos, "
            "i'm sorry emoji mashup, sorry emoji copy and paste, cute sorry emoji"
        ),
    ),
    _post(
        'congratulations-emoji-combos',
        title='Congratulations Emoji Combos: Emoji Kitchen Mashups to Celebrate Any Win',
        seo_title='Congratulations Emoji Combos: Emoji Kitchen Win Mashups',
        seo_description=(
            'Fun congratulations emoji combos to try in Emoji Kitchen for graduations, '
            'new jobs, engagements, babies, and big wins. Make a mashup, save it, and send.'
        ),
        focus_keyword_title='congratulations emoji combos',
        focus_keyword_description='congratulations emoji combos',
        seo_keywords=(
            'congratulations emoji combos, congrats emoji kitchen, congratulations emoji mashup, '
            'celebration emoji combos, graduation emoji combos, new job emoji'
        ),
    ),
    _post(
        'emoji-kitchen-google-docs',
        title='How to Use Emoji Kitchen in Google Docs and Slides (Step-by-Step)',
        seo_title='How to Use Emoji Kitchen in Google Docs and Slides',
        seo_description=(
            'Use Emoji Kitchen in Google Docs and Google Slides on desktop or mobile. '
            'Combine two emojis, copy or save transparent PNG stickers, animate, and export.'
        ),
        focus_keyword_title='emoji kitchen google docs',
        focus_keyword_description='emoji kitchen in google docs and google slides',
        seo_keywords=(
            'emoji kitchen google docs, emoji kitchen google slides, '
            'add emoji kitchen stickers to google docs, paste emoji mashups in google slides, '
            'custom emoji png google docs'
        ),
    ),
)

BATCH1_SLUGS = tuple(p['slug'] for p in BATCH1_POSTS)
