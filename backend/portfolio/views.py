from django.shortcuts import render
# Create your views here.
from rest_framework import viewsets, mixins
from rest_framework.permissions import AllowAny
from .models import Skill, Project, BlogPost
from .serializers import (
    SkillSerializer,
    ProjectListSerializer,
    ProjectDetailSerializer,
    BlogPostListSerializer,
    BlogPostDetailSerializer,
)


class ReadOnlyViewSet(
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    viewsets.GenericViewSet,
):
    """Public, read-only viewset. List + detail only — no create/update/delete from the API."""
    permission_classes = [AllowAny]
    lookup_field = "slug"


class SkillViewSet(ReadOnlyViewSet):
    queryset = Skill.objects.all()
    serializer_class = SkillSerializer
    lookup_field = "pk"  # skills don't have slugs; look up by id


class ProjectViewSet(ReadOnlyViewSet):
    queryset = Project.objects.filter(status="published").prefetch_related("skills")
    
    def get_serializer_class(self):
        if self.action == "list":
            return ProjectListSerializer
        return ProjectDetailSerializer


class BlogPostViewSet(ReadOnlyViewSet):
    queryset = BlogPost.objects.filter(status="published")

    def get_serializer_class(self):
        if self.action == "list":
            return BlogPostListSerializer
        return BlogPostDetailSerializer