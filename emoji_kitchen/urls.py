from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from kitchen.views import public_sitemap
from django.templatetags.static import static as static_url
from django.urls import path, include
from django.views.generic.base import RedirectView

from kitchen.sitemaps import BlogPostSitemap, ComboPageSitemap, StaticViewSitemap

sitemaps = {
    'static': StaticViewSitemap,
    'combos': ComboPageSitemap,
    'blog': BlogPostSitemap,
}

urlpatterns = [
    path('admin/', admin.site.urls),
    path('ckeditor/', include('ckeditor_uploader.urls')),
    path('sitemap.xml', public_sitemap, {'sitemaps': sitemaps}, name='sitemap'),
    # Browsers request /favicon.ico at the root regardless of the <link rel="icon">
    # tag in base.html, so redirect it to the 48px PNG favicon instead of 404ing.
    path('favicon.ico', RedirectView.as_view(url=static_url('kitchen/img/favicon-48x48.png')), name='favicon_ico'),
    path('', include('kitchen.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
