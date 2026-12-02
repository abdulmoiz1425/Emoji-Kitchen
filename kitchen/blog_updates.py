"""Helpers for rewriting the stored HTML of blog posts section by section.

The posts were pasted from a word processor, so their HTML is full of nested <span> styling.
Everything here works on whole top-level blocks (headings, paragraphs, lists, tables), never on
individual words, so the styling inside untouched blocks is left exactly as it is.
"""
import re
from html import unescape
from html.parser import HTMLParser

BLOCK_TAGS = {'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'p', 'ul', 'ol', 'table', 'blockquote', 'div', 'pre'}


class BlockError(Exception):
    """The HTML is not in a shape the updater understands; nothing should be changed."""


def norm(text):
    """Comparable form of a heading or sentence (case, curly quotes, spacing, trailing punctuation)."""
    text = unescape(re.sub(r'<[^>]+>', ' ', text or ''))
    text = text.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')
    text = text.replace(' ', ' ')
    return ' '.join(text.split()).lower().rstrip(' :?.!')


def plain(html):
    """Readable text of an HTML fragment."""
    return ' '.join(unescape(re.sub(r'<[^>]+>', ' ', html)).replace(' ', ' ').split())


class Block:
    def __init__(self, tag, html):
        self.tag = tag
        self.html = html

    @property
    def text(self):
        return plain(self.html)

    def is_heading(self, level=None):
        return self.tag in ('h2', 'h3') if level is None else self.tag == level

    def __repr__(self):
        return f'<{self.tag}> {self.text[:60]}'


class _Splitter(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=False)
        self.source = source
        self.line_starts = [0]
        for match in re.finditer('\n', source):
            self.line_starts.append(match.end())
        self.depth = 0
        self.top_tag = None
        self.start = 0
        self.spans = []

    def _pos(self):
        line, col = self.getpos()
        return self.line_starts[line - 1] + col

    def handle_starttag(self, tag, attrs):
        if tag in BLOCK_TAGS:
            if self.depth == 0:
                self.top_tag = tag
                self.start = self._pos()
            if tag == self.top_tag or self.depth > 0:
                self.depth += 1

    def handle_endtag(self, tag):
        if tag in BLOCK_TAGS and self.depth > 0:
            self.depth -= 1
            if self.depth == 0:
                end = self._pos() + len(f'</{tag}>')
                self.spans.append((self.top_tag, self.start, end))
                self.top_tag = None


def split_blocks(source):
    """Return the top-level blocks of `source`. Raises BlockError if text sits outside any block."""
    splitter = _Splitter(source)
    splitter.feed(source)
    splitter.close()
    blocks, cursor = [], 0
    for tag, start, end in splitter.spans:
        stray = source[cursor:start]
        if stray.strip():
            raise BlockError(f'text outside any block near: {plain(stray)[:80]!r}')
        blocks.append(Block(tag, source[start:end]))
        cursor = end
    if source[cursor:].strip():
        raise BlockError(f'text after the last block: {plain(source[cursor:])[:80]!r}')
    return blocks


def join_blocks(blocks):
    return '\n\n'.join(block.html for block in blocks) + '\n'


# ── Building blocks of new HTML ──────────────────────────────────────────────

def _esc(text):
    return text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def h2(text):
    return Block('h2', f'<h2>{_esc(text)}</h2>')


def p(text):
    return Block('p', f'<p>{_esc(text)}</p>')


def quick(text):
    return Block('p', f'<p><strong>Quick answer:</strong> {_esc(text)}</p>')


def ol(items):
    return Block('ol', '<ol>\n' + '\n'.join(f'<li>{_esc(i)}</li>' for i in items) + '\n</ol>')


def links(items):
    """A list of (text, path) pairs as clickable links."""
    return Block('ul', '<ul>\n' + '\n'.join(f'<li><a href="{path}">{_esc(text)}</a></li>' for text, path in items) + '\n</ul>')


# ── Operations on a post's blocks. Each returns (blocks, note) or raises BlockError. ────

def _starts_with(block, label):
    return norm(block.text).startswith(label)


def _is_keeper(block):
    """Blocks at the very end of a section that must survive a rewrite of that section."""
    return block.text == '' or _starts_with(block, 'editorial note')


def _find_heading(blocks, heading, tags=('h2',)):
    hits = [i for i, b in enumerate(blocks) if b.tag in tags and norm(b.text) == norm(heading)]
    return hits


def replace_intro(blocks, lead, new_blocks):
    """Replace the opening paragraphs and the quick-answer paragraph (everything between the
    `lead` blocks, such as a title line, and the first H2 after them)."""
    if len(blocks) <= lead:
        raise BlockError('post is shorter than expected')
    if blocks[lead].html == new_blocks[0].html:
        return blocks, 'already applied'
    end = next((i for i in range(lead, len(blocks)) if blocks[i].tag == 'h2'), None)
    if end is None or end == lead:
        raise BlockError('could not find where the introduction ends')
    region = blocks[lead:end]
    if not any(_starts_with(b, 'quick answer') for b in region):
        raise BlockError('the introduction region has no "Quick answer" paragraph, so it is not the right region')
    if any(b.tag != 'p' for b in region):
        raise BlockError('the introduction region contains something other than paragraphs')
    return blocks[:lead] + new_blocks + blocks[end:], f'replaced {len(region)} block(s) with {len(new_blocks)}'


def replace_section(blocks, old_heading, new_blocks):
    """Replace a whole section (its heading and everything up to the next H2), keeping any trailing
    empty paragraph or editorial note. `new_blocks[0]` is the new heading."""
    new_heading = new_blocks[0].text
    if _find_heading(blocks, new_heading) and not _find_heading(blocks, old_heading):
        return blocks, 'already applied'
    hits = _find_heading(blocks, old_heading)
    if len(hits) != 1:
        raise BlockError(f'heading "{old_heading}" found {len(hits)} times (expected exactly 1)')
    i = hits[0]
    j = next((k for k in range(i + 1, len(blocks)) if blocks[k].tag == 'h2'), len(blocks))
    while j - 1 > i and _is_keeper(blocks[j - 1]):
        j -= 1
    return blocks[:i] + new_blocks + blocks[j:], f'replaced {j - i} block(s) with {len(new_blocks)}'


def replace_under_heading(blocks, heading, first, count, new_blocks):
    """Replace `count` blocks that start `first` blocks after a heading (the heading itself stays)."""
    hits = _find_heading(blocks, heading)
    if len(hits) != 1:
        raise BlockError(f'heading "{heading}" found {len(hits)} times (expected exactly 1)')
    start = hits[0] + 1 + first
    end = start + count
    if blocks[start].html == new_blocks[0].html:
        return blocks, 'already applied'
    target = blocks[start:end]
    if len(target) != count or any(b.tag != 'p' for b in target):
        raise BlockError(f'expected {count} paragraph(s) under "{heading}"')
    return blocks[:start] + new_blocks + blocks[end:], f'replaced {count} paragraph(s) with {len(new_blocks)}'


def replace_paragraph_containing(blocks, heading, needle, new_block, tag='p'):
    """Replace the one block (a paragraph unless `tag` says otherwise) in a section whose text contains `needle`."""
    hits = _find_heading(blocks, heading)
    if len(hits) != 1:
        raise BlockError(f'heading "{heading}" found {len(hits)} times (expected exactly 1)')
    i = hits[0]
    j = next((k for k in range(i + 1, len(blocks)) if blocks[k].tag == 'h2'), len(blocks))
    if any(b.html == new_block.html for b in blocks[i:j]):
        return blocks, 'already applied'
    found = [k for k in range(i + 1, j) if blocks[k].tag == tag and norm(needle) in norm(blocks[k].text)]
    if len(found) != 1:
        raise BlockError(f'paragraph containing "{needle}" found {len(found)} times (expected exactly 1)')
    return blocks[:found[0]] + [new_block] + blocks[found[0] + 1:], 'replaced 1 paragraph'


def remove_paragraph_containing(blocks, needle):
    """Delete every paragraph whose text contains `needle` (editor leftovers). No-op when none is left."""
    keep = [b for b in blocks if not (b.tag == 'p' and norm(needle) in norm(b.text))]
    if len(keep) == len(blocks):
        return blocks, 'already applied'
    return keep, f'removed {len(blocks) - len(keep)} paragraph(s)'


def drop_title_line(blocks, text):
    """Delete a duplicate title line (a heading or paragraph repeating the post title) when it is the
    first block. No-op when that text is no longer anywhere in the post."""
    if blocks and norm(blocks[0].text) == norm(text):
        return blocks[1:], 'removed 1 block'
    if any(norm(b.text) == norm(text) for b in blocks):
        raise BlockError(f'title line "{text}" is not the first block')
    return blocks, 'already applied'


def rename_heading(blocks, old, new, tags=('h2',)):
    """Rename one heading. 'already applied' when `new` exists and `old` does not."""
    old_hits, new_hits = _find_heading(blocks, old, tags), _find_heading(blocks, new, tags)
    if new_hits and not old_hits:
        return blocks, 'already applied'
    if len(old_hits) != 1:
        raise BlockError(f'heading "{old}" found {len(old_hits)} times (expected exactly 1)')
    i = old_hits[0]
    tag = blocks[i].tag
    blocks = list(blocks)
    blocks[i] = Block(tag, f'<{tag}>{_esc(new)}</{tag}>')
    return blocks, 'renamed 1 heading'


def insert_after_quick_answer(blocks, new_block, skip_if):
    """Insert `new_block` right after the intro's "Quick answer" paragraph, unless some block already
    contains `skip_if` (so a post that has the note anywhere is left alone)."""
    if any(norm(skip_if) in norm(b.text) for b in blocks):
        return blocks, 'already applied'
    end = next((i for i, b in enumerate(blocks) if b.tag == 'h2'), len(blocks))
    hits = [i for i in range(end) if blocks[i].tag == 'p' and _starts_with(blocks[i], 'quick answer')]
    if len(hits) != 1:
        raise BlockError(f'"Quick answer" paragraph found {len(hits)} times before the first H2 (expected exactly 1)')
    k = hits[0] + 1
    return blocks[:k] + [new_block] + blocks[k:], 'inserted 1 paragraph'


def insert_before_heading(blocks, heading, new_blocks, level='h2'):
    """Insert `new_blocks` directly before one heading. 'already applied' when the first new block is
    already in the post (so a re-run, or a post that got the text another way, is left alone)."""
    if any(b.html == new_blocks[0].html for b in blocks):
        return blocks, 'already applied'
    hits = _find_heading(blocks, heading, (level,))
    if len(hits) != 1:
        raise BlockError(f'heading "{heading}" found {len(hits)} times (expected exactly 1)')
    i = hits[0]
    return blocks[:i] + list(new_blocks) + blocks[i:], f'inserted {len(new_blocks)} block(s) before "{heading}"'


def raw(tag, html):
    """Any whole block (list, heading, paragraph) written by hand. `html` must start with <tag> and end with </tag>."""
    if not (html.startswith(f'<{tag}') and html.endswith(f'</{tag}>')):
        raise ValueError(f'raw needs a whole <{tag}>…</{tag}> element')
    return Block(tag, html)


def h3(text):
    return Block('h3', f'<h3>{_esc(text)}</h3>')


def raw_p(html):
    """A paragraph whose HTML (links, bold) is written by hand. `html` must be a whole <p>…</p>."""
    if not (html.startswith('<p>') and html.endswith('</p>')):
        raise ValueError('raw_p needs a whole <p>…</p> element')
    return Block('p', html)


def rename_toc_entry(blocks, old, new):
    """Rename one entry of the plain-text table of contents (a list right after the "Table of Contents" heading)."""
    hits = _find_heading(blocks, 'Table of Contents')
    if len(hits) != 1 or hits[0] + 1 >= len(blocks) or blocks[hits[0] + 1].tag != 'ol':
        raise BlockError('table of contents not found')
    toc = blocks[hits[0] + 1]
    if new in toc.text and old not in toc.text:
        return blocks, 'already applied'
    if toc.html.count(old) != 1:
        raise BlockError(f'table of contents entry "{old}" not found as plain text')
    blocks = list(blocks)
    blocks[hits[0] + 1] = Block('ol', toc.html.replace(old, new))
    return blocks, 'renamed 1 entry'


# ── Planning an update for one post ──────────────────────────────────────────

FIELDS = ('title', 'excerpt', 'seo_title', 'seo_description')
# Social fields are only touched for posts whose update lists them (blank = fall back to the SEO fields).
OPTIONAL_FIELDS = ('og_title', 'og_description')


def fields_for(update):
    """The fields one post's update manages: the four core ones plus any optional ones it names."""
    return FIELDS + tuple(f for f in OPTIONAL_FIELDS if f in update['fields'])


class PostPlan:
    """What would change for one post. Nothing is saved here."""

    def __init__(self, slug):
        self.slug = slug
        self.field_changes = {}      # field -> (old, new)
        self.operations = []         # (name, status, note)
        self.new_content = None
        self.error = None
        self.old_words = self.new_words = 0

    @property
    def ok(self):
        return self.error is None


def plan_post(slug, current, update):
    """`current` is a dict with the post's fields and content; `update` is its entry in POST_UPDATES."""
    plan = PostPlan(slug)
    for field in fields_for(update):
        new = update['fields'][field]
        if (current.get(field) or '') != new:
            plan.field_changes[field] = (current.get(field) or '', new)
    try:
        blocks = split_blocks(current['content'])
    except BlockError as exc:
        plan.error = f'could not read the article HTML: {exc}'
        return plan
    plan.old_words = len(plain(current['content']).split())
    for name, operation in update['operations']:
        try:
            blocks, note = operation(blocks)
        except BlockError as exc:
            plan.operations.append((name, 'FAILED', str(exc)))
            plan.error = f'"{name}": {exc}'
            return plan
        plan.operations.append((name, 'already done' if note == 'already applied' else 'will change', note))
    plan.new_content = join_blocks(blocks)
    plan.new_words = len(plain(plan.new_content).split())
    return plan
