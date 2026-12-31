"""Create or update the seven Batch 2 blog posts (2026-12-31).

    python manage.py seed_blog_batch2            # dry run
    python manage.py seed_blog_batch2 --apply    # write to the database

Safe by default: nothing is saved unless --apply is given. Running twice with
--apply is idempotent for all seeded fields, the featured WebP cover, and the
JPEG og:image, and does not call post.save() when nothing changed, so
updated_at stays put.
"""
from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone
from django.utils.html import strip_tags

from kitchen.blog_seed_batch2 import BATCH2_POSTS
from kitchen.blog_seed_utils import (
    assign_versioned_cover,
    assign_versioned_og_image,
    cover_versioned_filename,
    desired_seed_content,
    featured_is_current,
    og_is_current,
)
from kitchen.models import BlogPost

UPDATE_FIELDS = (
    'title',
    'excerpt',
    'seo_title',
    'seo_description',
    'focus_keyword_title',
    'focus_keyword_description',
    'seo_keywords',
    'og_title',
    'og_description',
    'canonical_url',
    'content',
    'status',
    'reading_time',
)


def _reading_time(content):
    return max(1, round(len(strip_tags(content).split()) / 200))


def _canonical(slug):
    origin = (getattr(settings, 'SITE_URL', None) or 'https://emojikitchenhub.com').rstrip('/')
    return f'{origin}/blog/{slug}/'


class Command(BaseCommand):
    help = (
        'Create or update the seven Batch 2 blog posts '
        '(dry run unless --apply is given).'
    )

    def add_arguments(self, parser):
        parser.add_argument(
            '--apply',
            action='store_true',
            help='Save the posts, covers, and og:images to the database.',
        )

    def handle(self, *args, **options):
        apply_changes = options['apply']
        total_changes = 0
        created = 0
        updated = 0
        unchanged = 0

        for spec in BATCH2_POSTS:
            slug = spec['slug']
            cover_path = spec['cover_path']
            og_path = spec['og_path']
            content_path = spec['content_path']

            if not cover_path.is_file():
                raise CommandError(f'Cover image missing: {cover_path}')
            if not og_path.is_file():
                raise CommandError(f'OG JPEG missing: {og_path}')
            if not content_path.is_file():
                raise CommandError(f'Content fixture missing: {content_path}')

            fixture = content_path.read_text(encoding='utf-8')
            if not fixture.strip():
                raise CommandError(f'Content fixture is empty: {content_path}')

            existing = BlogPost.objects.filter(slug=slug).first()
            content = desired_seed_content(fixture, existing.content if existing else '')
            desired = {**spec['fields'], 'content': content, 'status': BlogPost.STATUS_PUBLISHED}
            desired['canonical_url'] = _canonical(slug)
            desired['reading_time'] = _reading_time(content)
            image_bytes = cover_path.read_bytes()
            jpg_bytes = og_path.read_bytes()
            cover_name = cover_versioned_filename(spec['cover_filename'], image_bytes)
            og_name = cover_versioned_filename(spec['og_filename'], jpg_bytes)

            self.stdout.write(self.style.MIGRATE_HEADING(f'\n{slug}'))
            self.stdout.write(f'  web address: /blog/{slug}/')

            post_changes = 0
            cover_changes = False
            og_changes = False

            if existing is None:
                post_changes = len(UPDATE_FIELDS) + 2
                cover_changes = True
                og_changes = True
                self.stdout.write(
                    f'  action: create new published post ({len(strip_tags(content).split())} words, '
                    f'cover={cover_name}, og={og_name})'
                )
            else:
                for field in UPDATE_FIELDS:
                    old = getattr(existing, field)
                    new = desired[field]
                    if (old or '') != (new or ''):
                        post_changes += 1
                if not featured_is_current(existing, image_bytes, spec['cover_filename']):
                    post_changes += 1
                    cover_changes = True
                if not og_is_current(existing, jpg_bytes, spec['og_filename']):
                    post_changes += 1
                    og_changes = True
                if post_changes == 0:
                    self.stdout.write('  action: no changes needed')
                else:
                    self.stdout.write(f'  action: update existing post (id={existing.pk}, {post_changes} field(s))')

            total_changes += post_changes

            if not apply_changes:
                continue

            if post_changes == 0:
                unchanged += 1
                continue

            with transaction.atomic():
                if existing is None:
                    post = BlogPost(slug=slug, publish_date=timezone.now())
                    for field in UPDATE_FIELDS:
                        setattr(post, field, desired[field])
                    assign_versioned_cover(post, image_bytes, spec['cover_filename'])
                    assign_versioned_og_image(post, jpg_bytes, spec['og_filename'])
                    post.save()
                    created += 1
                    self.stdout.write(self.style.SUCCESS(f'  created id={post.pk}'))
                else:
                    for field in UPDATE_FIELDS:
                        setattr(existing, field, desired[field])
                    if cover_changes:
                        assign_versioned_cover(existing, image_bytes, spec['cover_filename'])
                    if og_changes:
                        assign_versioned_og_image(existing, jpg_bytes, spec['og_filename'])
                    existing.save()
                    updated += 1
                    self.stdout.write(self.style.SUCCESS(f'  updated id={existing.pk}'))

        if not apply_changes:
            self.stdout.write(
                self.style.WARNING(
                    f'\nDry run only — {total_changes} change(s) pending across {len(BATCH2_POSTS)} posts. '
                    'Run again with --apply to write to the database.'
                )
            )
        else:
            self.stdout.write(
                self.style.SUCCESS(
                    f'\nDone: created={created}, updated={updated}, unchanged={unchanged}.'
                )
            )
