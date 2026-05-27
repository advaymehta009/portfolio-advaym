from django.contrib import admin
from .models import Skill, Project, BlogPost


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "order", "is_featured")
    list_filter = ("category", "is_featured")
    list_editable = ("category", "order", "is_featured")
    search_fields = ("name",)
    ordering = ("category", "order", "name")


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "is_featured", "order", "updated_at")
    list_filter = ("status", "is_featured")
    list_editable = ("status", "is_featured", "order")
    search_fields = ("title", "tagline", "description", "tech_stack")
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ("skills",)
    readonly_fields = ("created_at", "updated_at")

    fieldsets = (
        ("Core", {
            "fields": ("title", "slug", "tagline", "description", "tech_stack"),
        }),
        ("Links", {
            "fields": ("github_url", "live_url", "writeup_url"),
        }),
        ("Visual & Metadata", {
            "fields": ("cover_image", "skills", "status", "is_featured", "order"),
        }),
        ("Timestamps", {
            "fields": ("created_at", "updated_at"),
            "classes": ("collapse",),
        }),
    )


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "published_at", "updated_at")
    list_filter = ("status",)
    list_editable = ("status",)
    search_fields = ("title", "excerpt", "body")
    prepopulated_fields = {"slug": ("title",)}
    date_hierarchy = "published_at"
    readonly_fields = ("created_at", "updated_at")