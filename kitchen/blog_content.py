"""The new text for the four blog posts, from the "Remaining Content Updates" document.

Two sentences in the document were notes to the editor ("should not be described as ...");
they are written here as ordinary statements for visitors.
"""
from functools import partial

from . import blog_updates as bu
from .blog_updates import h2, h3, links, ol, p, quick

HOME = '/'
GBOARD = '/blog/emoji-kitchen-gboard/'
SAMSUNG = '/blog/emoji-kitchen-samsung/'
IPHONE = '/blog/emoji-kitchen-iphone/'
WHATSAPP = '/blog/emoji-kitchen-whatsapp/'

# The visible "unofficial, not Google" line used on the newer posts (on-pc, discord, not-working).
QUICK_NOTE_GBOARD = bu.raw_p(
    '<p><strong>Quick note:</strong> Emoji Kitchen Hub (<a href="/">emojikitchenhub.com</a>) is an '
    '<strong>unofficial, fan-made</strong> website. It is <strong>not run by Google</strong> and isn\'t affiliated '
    'with Google, Gboard, or Android. Google\'s own Emoji Kitchen feature is a separate product, and what it offers '
    'can differ from the mixer on this site.</p>')
QUICK_NOTE_SAMSUNG = bu.raw_p(
    '<p><strong>Quick note:</strong> Emoji Kitchen Hub (<a href="/">emojikitchenhub.com</a>) is an '
    '<strong>unofficial, fan-made</strong> website. It is <strong>not run by Google</strong> and isn\'t affiliated '
    'with Google, Gboard, Android, or Samsung. Google\'s own Emoji Kitchen feature is a separate product, and what '
    'it offers can differ from the mixer on this site.</p>')
QUICK_NOTE_WHATSAPP = bu.raw_p(
    '<p><strong>Quick note:</strong> Emoji Kitchen Hub (<a href="/">emojikitchenhub.com</a>) is an '
    '<strong>unofficial, fan-made</strong> website. It is <strong>not run by Google</strong> and isn\'t affiliated '
    'with Google, Gboard, Android, or WhatsApp. Google\'s own Emoji Kitchen feature is a separate product, and what '
    'it offers can differ from the mixer on this site.</p>')
UNOFFICIAL_MARKER = 'unofficial, fan-made'

# 2026-12-02 ranking push for the Gboard post (pos 10.8 -> 13.3 in Nov). Title/meta stay (changed 30 Nov, 14-day freeze).
# Every pair below is checked against kitchen/data/emoji_combos.json by the tests.
GBOARD_PAIRS = [
    ('💙', '🧁', 'a colour swap: a heart repaints the other emoji, here a blue cupcake'),
    ('😂', '🍋', 'a face on an object: the lemon gets tears of joy'),
    ('🤔', '🧐', 'two faces fused into one new expression'),
    ('🤠', '🐸', 'a hat or accessory moves onto an animal'),
    ('🐟', '⭐', 'two ideas that make a third: a starfish'),
    ('🥰', '🥰', 'the same emoji twice, for an extra-strong version'),
]


def _mixer_href(first, second):
    from urllib.parse import quote
    return f'/?emoji1={quote(first)}&amp;emoji2={quote(second)}#kitchen'


GBOARD_COMBOS_BLOCKS = [
    h2('Emoji Kitchen Combinations to Try on Gboard'),
    p('Not sure which pair to start with? These kinds of mashups show how Gboard mixes two emojis. Pick the first '
      'emoji in Gboard, then the second, and look for the sticker above the keyboard.'),
    bu.raw('ul', '<ul>\n' + '\n'.join(
        f'<li><a href="{_mixer_href(a, b)}">{a} + {b}</a>: {note}.</li>' for a, b, note in GBOARD_PAIRS) + '\n</ul>'),
    bu.raw_p('<p>Each link opens the pair in the free <a href="/">Emoji Kitchen emoji mixer</a> on this site, so you can '
             'preview it in a browser first. For more ideas and the basics in one place, see our '
             '<a href="/emoji-kitchen-guide/">how to use Emoji Kitchen guide</a>.</p>'),
]

GBOARD_NOT_SHOWING_EXTRA = [
    bu.raw_p('<p><strong>Check the sticker setting.</strong> On many Gboard versions, mashup suggestions depend on an '
             '<strong>Emoji stickers</strong> option in Gboard settings, usually under <em>Emojis, Stickers &amp; '
             'GIFs</em>. If it is off, turn it on and reopen the chat. Menu names can differ by version.</p>'),
    p('When a pair has no artwork, Gboard may show a small ghost or a message such as "Nothing to see here" instead '
      'of a sticker. That means the pair is not supported, not that the feature is broken; pick a different second '
      'emoji.'),
]

GBOARD_EXTRA_FAQS = [
    h3('Where is the Emoji stickers setting in Gboard?'),
    p('Open Gboard settings and look under Emojis, Stickers & GIFs for an Emoji stickers option. The exact wording '
      'can change between Gboard versions, so use the search box in Gboard settings if you cannot find it.'),
    h3('What are good Emoji Kitchen combinations to try on Gboard?'),
    p('Start with a colour heart plus an object, like 💙 + 🧁, a face plus food, like 😂 + 🍋, or the same emoji '
      'twice, like 🥰 + 🥰. Faces, hearts, animals and food usually have the most mashups.'),
]

GBOARD_OTHER_DEVICES_LINKS = links([('iPhone guide', IPHONE), ('Samsung Galaxy guide', SAMSUNG), ('WhatsApp guide', WHATSAPP)])
GBOARD_OTHER_DEVICES_P = p('For Apple devices, use the iPhone guide. On a Samsung Galaxy phone, the Samsung guide '
                           'explains how to switch from Samsung Keyboard to Gboard. For sending a mashup in a chat, '
                           'see the WhatsApp guide.')

POST_UPDATES = {
    # ───────────────────────────────────────────────────────────────── Gboard
    'emoji-kitchen-gboard': {
        'fields': {
            'title': 'How to Use Emoji Kitchen on Gboard (Android Guide)',
            'excerpt': 'Use Emoji Kitchen on Gboard: turn it on, pick a pair, send the mashup sticker, and fix it when '
                       'suggestions are missing on Android.',
            'seo_title': 'Emoji Kitchen on Gboard: How to Use It and Fix It',
            'seo_description': 'Mix two emojis into one sticker with Gboard on Android: the steps, Browse and favorites, '
                               'and what to do when Emoji Kitchen is not showing.',
        },
        'operations': [
            # spec 2026-11-17: the duplicate title heading goes, and the intro starts right under the H1
            ('duplicate title heading', partial(bu.drop_title_line, text='Emoji Kitchen Gboard: How to Use, Enable & Fix It')),
            ('introduction and quick answer', partial(bu.replace_intro, lead=0, new_blocks=[
                p("Emoji Kitchen is built into Gboard, Google's keyboard for Android. Pick an emoji and Gboard can "
                  'suggest sticker-style mashups that mix it with another emoji, which you can send in chats like any '
                  'other sticker.'),
                p("This guide covers how to turn it on, how to pick a pair, how Browse and favorites work, and what to "
                  "check when mashups don't show up. Menus can vary a little by phone, app and Gboard version."),
                quick('Make Gboard your active keyboard, open a chat, tap the emoji button and tap an emoji. Mashup '
                      'suggestions usually appear above the emoji panel; tap a second emoji to change the mix, then tap '
                      'a sticker to send it. No suggestions? Try a different pair or update Gboard.'),
                QUICK_NOTE_GBOARD,
            ])),
            ('how-to heading', partial(bu.rename_heading, old='How to Use Emoji Kitchen Gboard on Android',
                                       new='How to Use Emoji Kitchen on Gboard, Step by Step')),
            ('editor note in the how-to section', partial(bu.replace_paragraph_containing,
                heading='How to Use Emoji Kitchen on Gboard, Step by Step', needle='Keep the Gboard article focused',
                new_block=bu.raw_p('<p>Want pair ideas first? Browse ready-made sets on our <a href="/emoji-combos/">emoji '
                                   'combos</a> page, or test two emojis in the <a href="/">Emoji Kitchen Hub mixer</a> to '
                                   'see if a mashup exists.</p>'))),
            ('image placeholder', partial(bu.remove_paragraph_containing, needle='[Image: Gboard emoji panel')),
            ('cross-device section', partial(bu.replace_section, old_heading='Gboard Emoji Kitchen on iPhone and Other Devices', new_blocks=[
                h2('Using Emoji Kitchen on Other Devices'),
                p('This article focuses on the Gboard workflow on Android. The browser-based mixer on Emoji Kitchen Hub '
                  'is a separate option for exploring supported combinations without relying on the same keyboard interface.'),
                GBOARD_OTHER_DEVICES_P,
                GBOARD_OTHER_DEVICES_LINKS,
                p('The browser tool and Gboard can differ in supported combinations, controls, output and saving behavior. '
                  'Follow the instructions for the product you are actually using.'),
            ])),
            # the section above is already live under its new heading, so its two changed blocks are edited in place
            ('cross-device guide sentence', partial(bu.replace_paragraph_containing,
                heading='Using Emoji Kitchen on Other Devices', needle='For Apple-device instructions',
                new_block=GBOARD_OTHER_DEVICES_P)),
            ('cross-device guide links', partial(bu.replace_paragraph_containing,
                heading='Using Emoji Kitchen on Other Devices', needle='iPhone guide', tag='ul',
                new_block=GBOARD_OTHER_DEVICES_LINKS)),
            ('final call to action', partial(bu.replace_section, old_heading='Make Your Next Gboard Emoji Mashup', new_blocks=[
                h2('Try Emoji Kitchen on Your Android Device'),
                p('Once Gboard is active, choose a compatible emoji pair and check whether a sticker-style suggestion '
                  "appears. If no result is available, try a different pair and check the application's behavior before "
                  'assuming the feature is broken.'),
                p('If you need a browser-based alternative, explore the Emoji Kitchen Hub mixer. Use the dedicated WhatsApp '
                  'guide when you need help sharing the result in a conversation.'),
                links([('Open the mixer', HOME), ('Read the WhatsApp guide', WHATSAPP)]),
            ])),
            # 2026-12-02 ranking push: combos to try, two more fixes, two more FAQs, links to the mixer and the guide
            ('combinations to try', partial(bu.insert_before_heading, heading='How the New Browse and Favorites Experience Works',
                                            new_blocks=GBOARD_COMBOS_BLOCKS)),
            ('sticker setting and unsupported pairs', partial(bu.insert_before_heading,
                                                              heading='Using Emoji Kitchen on Other Devices',
                                                              new_blocks=GBOARD_NOT_SHOWING_EXTRA)),
            # placed before the last question, so they stay inside the FAQ section (and its FAQPage data) even on the
            # live post, where a combo-links paragraph sits between the FAQs and the closing heading
            ('two more FAQs', partial(bu.insert_before_heading, heading='Is Emoji Kitchen available on iPhone?',
                                      level='h3', new_blocks=GBOARD_EXTRA_FAQS)),
        ],
    },
    # ──────────────────────────────────────────────────────────────── Samsung
    'emoji-kitchen-samsung': {
        'fields': {
            'title': 'Emoji Kitchen on Samsung: How to Get & Use It on Galaxy',
            'excerpt': "No—Samsung Keyboard doesn't have Emoji Kitchen, but Galaxy phones get it free via Gboard or a "
                       'browser mixer. Follow 5 quick steps to combine emojis.',
            'seo_title': 'Emoji Kitchen on Samsung: Get It on Galaxy With Gboard',
            'seo_description': "No—Samsung Keyboard doesn't have Emoji Kitchen, but Galaxy phones get it free via Gboard "
                               'or a browser mixer. Follow 5 quick steps to combine emojis.',
        },
        'operations': [
            # spec 2026-11-23: lead=0 also drops the duplicate "Emoji Kitchen Samsung: ..." title line
            ('introduction and quick answer', partial(bu.replace_intro, lead=0, new_blocks=[
                p("Looked for Emoji Kitchen on your Samsung Galaxy and found nothing? That's normal. Galaxy phones come "
                  "with Samsung Keyboard, and Emoji Kitchen is a feature of Gboard, Google's keyboard. Samsung Keyboard "
                  "has its own emoji and sticker tools, but not Google's mashups."),
                bu.raw_p('<p>This guide shows how to switch to Gboard in a few taps, how to send a mashup sticker, what '
                         "to do when suggestions don't appear, and how to make mashups in your browser if you'd rather "
                         'keep Samsung Keyboard. For the Gboard feature itself, see our <a href="/blog/emoji-kitchen-gboard/">'
                         'Emoji Kitchen on Gboard guide</a>. Menus can vary by Galaxy model and One UI version.</p>'),
                quick('Install Gboard from the Play Store, then go to Settings > General management > Keyboard list and '
                      'default > Default keyboard and pick Gboard. Open any chat, tap the emoji button and tap an emoji: '
                      'mashup stickers appear above the emoji panel. Nothing shows? Try another pair or update Gboard.'),
                QUICK_NOTE_SAMSUNG,
            ])),
            ('"Does Samsung Have Emoji Kitchen?" explanation', partial(bu.replace_under_heading,
                heading='Does Samsung Have Emoji Kitchen?', first=0, count=2, new_blocks=[
                p("No—Samsung Keyboard does not include Google's Emoji Kitchen. Samsung's built-in keyboard has its own "
                  "emoji tools (such as Emoji Pairs on supported One UI versions), which are separate from Google's "
                  'mashup stickers.'),
                p('You can still use Emoji Kitchen on any Samsung Galaxy phone in two ways: install Gboard from the '
                  'Play Store and set it as your default keyboard, or combine emojis in Samsung Internet or Chrome '
                  'with a browser mixer while keeping Samsung Keyboard.'),
            ])),
            ('unverified dated claim', partial(bu.replace_paragraph_containing,
                heading='Does Samsung Have Emoji Kitchen?', needle='June 2026 Android update', new_block=p(
                "In short: to get Google's Emoji Kitchen stickers on a Galaxy phone, you need Gboard installed and set "
                'as your keyboard, or you can use a browser-based mixer instead.'))),
            ('set-up heading', partial(bu.rename_heading, old='How to Get Emoji Kitchen Samsung Working on Your Galaxy',
                                       new='How to Get Emoji Kitchen on Your Samsung Galaxy')),
            ('FAQ heading', partial(bu.rename_heading, old='Emoji Kitchen Samsung FAQs', new='Emoji Kitchen on Samsung: FAQ')),
            ('mixer and combos link', partial(bu.replace_paragraph_containing,
                heading='How to Get Emoji Kitchen on Your Samsung Galaxy', needle='You can also use Emoji Kitchen on our site',
                new_block=bu.raw_p('<p>Want to see which pairs exist before you type? Test two emojis in the '
                                   '<a href="/">Emoji Kitchen Hub mixer</a>, or browse ready-made sets on our '
                                   '<a href="/emoji-combos/">emoji combos</a> page.</p>'))),
            ('WhatsApp and save guide links', partial(bu.replace_paragraph_containing,
                heading='How to Use Emoji Kitchen on Samsung Without Gboard', needle='WhatsApp guide can also help',
                new_block=bu.raw_p('<p>Sending mashups in WhatsApp? Our <a href="/blog/emoji-kitchen-whatsapp/">WhatsApp '
                                   'guide</a> covers stickers and saved images, and the '
                                   '<a href="/blog/how-to-save-download-emoji-kitchen-stickers/">save and download guide</a> '
                                   'shows how to keep a mashup on your phone.</p>'))),
            ('generator and maker links', partial(bu.replace_paragraph_containing,
                heading='Best Way to Use Emoji Kitchen on a Samsung Phone', needle='free emoji generator covers another way',
                new_block=bu.raw_p('<p>Want a random mashup for ideas? Try the <a href="/emoji-generator/">emoji '
                                   'generator</a>, or build your own pair with the <a href="/emoji-maker/">emoji maker</a>.</p>'))),
            ('final summary', partial(bu.replace_section, old_heading='Conclusion', new_blocks=[
                h2('Choosing the Right Emoji Workflow on Samsung'),
                p("Use Gboard when you specifically want to access Google's Emoji Kitchen on a supported Android setup. "
                  'Use Samsung Keyboard when you prefer its own features and controls.'),
                p("If the expected combination does not appear, check the active keyboard, try another emoji pair and "
                  "review the instructions for your device's software version. You can also explore the separate "
                  'browser-based mixer when you want to test available combinations outside the keyboard workflow.'),
                links([('Open the browser-based mixer', HOME)]),
            ])),
            # 2026-12-02 ranking push: one descriptive link to the homepage mixer in the no-Gboard section
            ('mixer link in the no-Gboard section', partial(bu.replace_paragraph_containing,
                heading='How to Use Emoji Kitchen on Samsung Without Gboard', needle='A browser mixer is the simplest alternative',
                new_block=bu.raw_p('<p>A browser mixer is the simplest alternative when you do not want to change keyboards. '
                                   'Our free <a href="/">Emoji Kitchen online mixer</a> runs in Samsung Internet or Chrome, '
                                   'so Samsung Keyboard can stay as your everyday keyboard.</p>'))),
            # 2026-12-26 CTR & query refresh: combine-emoji and Samsung Keyboard Emoji Pairs FAQs
            ('combine-emoji and Samsung Keyboard FAQs', partial(bu.insert_before_heading,
                heading='Can I use Emoji Kitchen in WhatsApp on Samsung?', level='h3', new_blocks=[
                bu.h3('How do I combine two emojis on a Samsung phone?'),
                p('Switch your default keyboard to Gboard in Settings > General management > Keyboard list and default, '
                  'then open any chat app, tap the emoji icon, and tap two emojis to see mashup stickers above the '
                  'keyboard. If you want to keep Samsung Keyboard, open the browser mixer on this site, pick two '
                  'emojis, and copy or save the sticker.'),
                bu.h3('Does Samsung Keyboard have its own emoji combiner like Emoji Kitchen?'),
                p("Samsung Keyboard does not have Google's Emoji Kitchen, though supported One UI versions include "
                  "Samsung's own Emoji Pairs feature for combining select emojis. For Google's full mashup sticker set "
                  'while typing, use Gboard instead.'),
            ])),
            # 2026-12-07 iPhone refresh: inbound link from the Samsung post
            ('iPhone guide link', partial(bu.insert_before_heading,
                heading='Why Is Emoji Kitchen Not Working on Samsung?', level='h2', new_blocks=[
                bu.raw_p('<p>On an iPhone instead? The same browser mixer works in Safari. See '
                         '<a href="/blog/emoji-kitchen-iphone/">Emoji Kitchen on iPhone</a>.</p>'),
            ])),
        ],
    },
    # ───────────────────────────────────────────────────────────────── iPhone
    'emoji-kitchen-iphone': {
        'fields': {
            # 2026-12-07 iPhone refresh is applied by seed_iphone_blog_post. These fields match that
            # refresh so a later update_blog_posts run does not restore the old title.
            'title': 'How to Use Emoji Kitchen on iPhone (Safari, iMessage and WhatsApp)',
            'excerpt': 'Use Emoji Kitchen on iPhone in Safari: mix two emojis, save the sticker to Photos, and send it in iMessage or WhatsApp. No app install needed.',
            'seo_title': 'Emoji Kitchen on iPhone: How to Mix Emojis (No App Needed)',
            'seo_description': 'Use Emoji Kitchen on iPhone in Safari: mix two emojis, save the sticker to Photos, and send it in iMessage or WhatsApp. No app install needed.',
        },
        'operations': [
            ('introduction and quick answer', partial(bu.replace_intro, lead=0, new_blocks=[
                p('The standard iPhone emoji keyboard inserts emoji characters into text. A sticker-style mashup is a '
                  'different format, so its creation and sharing workflow may differ.'),
                p('You can explore supported emoji combinations on iPhone through a browser-based mixer. The available '
                  'actions depend on the current tool, iOS version, browser and destination application.'),
                quick('Open the browser-based mixer, select two supported emojis and check whether a result appears. Use '
                      'the available copy or download control if it is supported. A sticker-style mashup is an image, not '
                      'a new emoji character added to the iPhone keyboard.'),
            ])),
            ('keyword-list paragraph', partial(bu.replace_paragraph_containing,
                heading='Can You Use Emoji Kitchen on iPhone?', needle='kitchen emoji iPhone', new_block=p(
                'The main question is how to create and use an image-based mashup on an Apple device. A browser-based tool '
                'provides a separate workflow from the standard iPhone emoji keyboard, which is designed for ordinary '
                'text characters.'))),
            ('final summary', partial(bu.replace_section, old_heading='Make Your Next Emoji Mix on iPhone', new_blocks=[
                h2('Using Emoji Kitchen on iPhone'),
                p('A browser-based mixer is a separate way to explore supported emoji combinations on iPhone. Select a '
                  'pair, check the result and use the available output options if they work with your browser and '
                  'destination application.'),
                p('For standard emoji characters, use the iPhone emoji keyboard. For instructions about sending a mashup '
                  'through WhatsApp, see the dedicated WhatsApp guide.'),
                links([('WhatsApp guide', WHATSAPP)]),
            ])),
            ('table of contents entry', partial(bu.rename_toc_entry, old='Make Your Next Emoji Mix on iPhone',
                                                new='Using Emoji Kitchen on iPhone')),
        ],
    },
    # ─────────────────────────────────────────────────────────────── WhatsApp
    'emoji-kitchen-whatsapp': {
        'fields': {
            'title': 'How to Share Emoji Kitchen Stickers in WhatsApp',
            # spec 2026-12-01: snippet rewrite; og_* cleared so they fall back to seo_title / seo_description
            'excerpt': 'How to send Emoji Kitchen mashups in WhatsApp: Gboard stickers on Android, browser-made images '
                       "on iPhone or PC, and fixes when they don't show.",
            'seo_title': 'Emoji Kitchen WhatsApp Stickers: Send on Android & iPhone',
            'seo_description': 'Send Emoji Kitchen mashups in WhatsApp: use Gboard on Android, or mix two emojis in a '
                               'browser on iPhone and attach the image. No app download needed.',
            'og_title': '',
            'og_description': '',
        },
        'operations': [
            ('duplicate title line', partial(bu.drop_title_line, text='Emoji Kitchen WhatsApp: How to Create and Send Stickers')),
            ('introduction and quick answer', partial(bu.replace_intro, lead=0, new_blocks=[
                p('Want to send an Emoji Kitchen mashup in a WhatsApp chat? WhatsApp has no mixer of its own, but you can still '
                  'send one. On Android, Gboard (Google\'s keyboard) suggests mashup stickers while you type in WhatsApp. On an '
                  'iPhone or a computer, you make the mashup in a browser first and send it as an image.'),
                bu.raw_p('<p>This guide covers both ways step by step, why a mashup arrives as a sticker or image rather than an '
                         'emoji character, and what to check when nothing shows up. iPhone users can also follow our '
                         '<a href="/blog/emoji-kitchen-iphone/">Emoji Kitchen on iPhone guide</a>, and the '
                         '<a href="/blog/how-to-save-download-emoji-kitchen-stickers/">save and download guide</a> shows how to keep a '
                         'mashup for later.</p>'),
                quick('On Android, set Gboard as your keyboard, open a WhatsApp chat, tap the emoji button and tap an emoji, then '
                      'tap a mashup sticker above the emoji panel to send it. On iPhone or PC, mix two emojis in the Emoji Kitchen '
                      'Hub mixer, copy or download the image, and paste or attach it in WhatsApp. No extra app is needed.'),
                QUICK_NOTE_WHATSAPP,
            ])),
            # spec 2026-11-17 §5: the visible unofficial / not-Google line (a no-op once the intro above carries it)
            ('unofficial quick note', partial(bu.insert_after_quick_answer, new_block=QUICK_NOTE_GBOARD,
                                              skip_if=UNOFFICIAL_MARKER)),
            # spec 2026-12-01 §2c: plainer Android heading
            ('Android heading', partial(bu.rename_heading, old='How to Use Emoji Kitchen WhatsApp Stickers on Android',
                                        new='How to Send Emoji Kitchen Stickers in WhatsApp on Android')),
            ('"What Is Emoji Kitchen on WhatsApp?" section', partial(bu.replace_section, old_heading='What Is Emoji Kitchen on WhatsApp?', new_blocks=[
                h2('What Is Emoji Kitchen in WhatsApp?'),
                p("Emoji Kitchen is Google's sticker-mixing feature, while WhatsApp is one of the applications in which a "
                  'result may be shared. WhatsApp does not create the mashup itself.'),
                p('A standard emoji appears as a text character, whereas a mashup is a designed image. The available method '
                  'for creating and sharing that image depends on the device, keyboard, browser and application version.'),
            ])),
            ('browser sharing section', partial(bu.replace_section, old_heading='How to Use Emoji Kitchen for WhatsApp in a Browser', new_blocks=[
                h2('How to Share a Browser-Created Mashup in WhatsApp'),
                p('A browser-based mixer is a separate option when the expected keyboard workflow is unavailable or when '
                  'you prefer to explore combinations in a browser.'),
                ol(['Open the Emoji Kitchen Hub mixer.', 'Choose the first emoji.',
                    'Choose a second emoji and check whether a result appears.',
                    'Use the available copy or download control if supported.',
                    'Open WhatsApp and select the intended conversation.',
                    'Paste the copied result if the application accepts it, or attach the saved image where supported.']),
                p("Copying behavior can vary between browsers and applications. If a copied image cannot be pasted, try "
                  "downloading the image and attaching it through WhatsApp's media picker."),
            ])),
            ('final summary', partial(bu.replace_section, old_heading='Create Your Next WhatsApp Sticker', new_blocks=[
                h2('Choose a Sharing Method That Works'),
                p('Use Gboard when you want to explore available Emoji Kitchen suggestions through a supported Android '
                  'workflow. Use a browser-based mixer when you need an alternative way to explore supported pairs.'),
                p('Before sharing, check that the result looks correct and that the destination application accepts the '
                  'chosen format. An image-based mashup and a standard text emoji are different types of content.'),
                links([('For Android keyboard instructions, see the Gboard guide', GBOARD),
                       ('For Samsung-specific keyboard guidance, see the Samsung guide', SAMSUNG)]),
            ])),
        ],
    },
}
