from django.urls import path
from django.views.generic import RedirectView

from . import views

# Old device URLs 404'd on the live site. The real posts are /blog/<slug>/.
# Query strings are not preserved.
_LEGACY_BLOG = (
    'emoji-kitchen-iphone',
    'emoji-kitchen-samsung',
    'emoji-kitchen-gboard',
    'emoji-kitchen-whatsapp',
)

urlpatterns = [
    path('', views.home, name='home'),
    path('emoji-maker/', views.emoji_maker, name='emoji_maker'),
    path('emoji-generator/', views.emoji_generator, name='emoji_generator'),
    path('emoji-art-editor/', views.emoji_art_editor, name='emoji_art_editor'),
    path('dot-art-generator/', views.dot_art_generator, name='dot_art_generator'),
    path('emoji-combos/', views.emoji_combos, name='emoji_combos'),
    path('ready-made-emoji-combo/', views.ready_made_emoji_combo, name='ready_made_emoji_combo'),
    path('emoji-combos/love/', views.emoji_combos_love, name='emoji_combos_love'),
    path('emoji-combos/cute/', views.emoji_combos_cute, name='emoji_combos_cute'),
    path('emoji-combos/aesthetic/', views.emoji_combos_aesthetic, name='emoji_combos_aesthetic'),
    path('emoji-combos/funny/', views.emoji_combos_funny, name='emoji_combos_funny'),
    path('emoji-combos/pink/', views.emoji_combos_pink, name='emoji_combos_pink'),
    path('emoji-combos/birthday/', views.emoji_combos_category, {'slug': 'birthday'}, name='emoji_combos_birthday'),
    path('emoji-combos/sad/', views.emoji_combos_category, {'slug': 'sad'}, name='emoji_combos_sad'),
    path('emoji-combos/friendship/', views.emoji_combos_category, {'slug': 'friendship'}, name='emoji_combos_friendship'),
    path('emoji-combos/bio/', views.emoji_combos_category, {'slug': 'bio'}, name='emoji_combos_bio'),
    path('emoji-combos/dark/', views.emoji_combos_category, {'slug': 'dark'}, name='emoji_combos_dark'),
    path('emoji-combos/christmas/', views.emoji_combos_category, {'slug': 'christmas'}, name='emoji_combos_christmas'),
    path('emoji-combos/new-year/', views.emoji_combos_category, {'slug': 'new-year'}, name='emoji_combos_new-year'),
    path('emoji-combos/winter/', views.emoji_combos_category, {'slug': 'winter'}, name='emoji_combos_winter'),
    path('emoji-combos/valentines/', views.emoji_combos_category, {'slug': 'valentines'}, name='emoji_combos_valentines'),
    path('emoji-combos/search/', views.emoji_combos_search, name='emoji_combos_search'),
    path('emoji-combos/mood/', views.emoji_combos_mood, name='emoji_combos_mood'),
    # Keyword pages. Every fixed page above is matched first; a slug that is not a known keyword is a 404.
    path('emoji-combos/<slug:slug>/', views.emoji_combos_tag, name='emoji_combos_tag'),
    path('emoji-keyboard/', views.emoji_keyboard, name='emoji_keyboard'),
    path('emoji-keyboard-for-pc/', views.emoji_keyboard_for_pc, name='emoji_keyboard_for_pc'),
    path('robots.txt', views.robots_txt, name='robots_txt'),
    path('ads.txt', views.ads_txt, name='ads_txt'),
    path('<str:key>.txt', views.indexnow_key_file, name='indexnow_key'),
    path('privacy/', views.privacy, name='privacy'),
    path('terms/', views.terms, name='terms'),
    path('contact/', views.contact, name='contact'),
    path('disclaimer/', views.disclaimer, name='disclaimer'),
    path('about-us/', views.about, name='about'),
    path('cookie-policy/', views.cookie_policy, name='cookie_policy'),
    path('emoji-kitchen-guide/', views.emoji_kitchen_guide, name='emoji_kitchen_guide'),
    path('blog/', views.blog, name='blog'),
    # Exact legacy blog path must come before blog/<slug>/ or it 404s as a missing post.
    path(
        'blog/free-emoji-generator/',
        RedirectView.as_view(url='/emoji-generator/', permanent=True, query_string=False),
        name='legacy_free_emoji_generator',
    ),
    path('blog/<slug:slug>/', views.blog_detail, name='blog_detail'),
    path('api/combo/', views.get_combo, name='get_combo'),
    path('api/sticker/', views.get_sticker, name='get_sticker'),
    path('api/combos-for/', views.get_combos_for_emoji, name='get_combos_for_emoji'),
    path('api/supported-emojis/', views.get_supported_emojis, name='get_supported_emojis'),
    path('api/random-combo/', views.get_random_combo, name='get_random_combo'),
]

urlpatterns += [
    path(
        f'{slug}/',
        RedirectView.as_view(url=f'/blog/{slug}/', permanent=True, query_string=False),
        name=f'legacy_{slug.replace("-", "_")}',
    )
    for slug in _LEGACY_BLOG
]
