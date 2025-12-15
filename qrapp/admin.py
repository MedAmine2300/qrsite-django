from django.contrib import admin
from .models import ProfileLink, Link

class LinkInline(admin.TabularInline):
    model = Link
    extra = 1

@admin.register(ProfileLink)
class ProfileLinkAdmin(admin.ModelAdmin):
    inlines = [LinkInline]
    prepopulated_fields = {"slug": ("title",)}
