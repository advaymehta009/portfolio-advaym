from rest_framework import serializers
from .models import Skill, Project, BlogPost


class SkillSerializer(serializers.ModelSerializer):
    category_display = serializers.CharField(source="get_category_display", read_only=True)

    class Meta:
        model = Skill
        fields = ["id", "name", "category", "category_display", "order", "is_featured"]


class ProjectListSerializer(serializers.ModelSerializer):
    """Lean serializer for list views — no full description."""
    skills = SkillSerializer(many=True, read_only=True)

    class Meta:
        model = Project
        fields = [
            "id", "slug", "title", "tagline", "tech_stack",
            "github_url", "live_url", "writeup_url",
            "cover_image", "is_featured", "skills", "updated_at",
        ]


class ProjectDetailSerializer(serializers.ModelSerializer):
    """Full serializer for detail views — includes description."""
    skills = SkillSerializer(many=True, read_only=True)

    class Meta:
        model = Project
        fields = [
            "id", "slug", "title", "tagline", "description", "tech_stack",
            "github_url", "live_url", "writeup_url",
            "cover_image", "is_featured", "skills",
            "created_at", "updated_at",
        ]


class BlogPostListSerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogPost
        fields = ["id", "slug", "title", "excerpt", "published_at"]


class BlogPostDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogPost
        fields = ["id", "slug", "title", "excerpt", "body", "published_at", "updated_at"]