from django.db import models
from django.utils.text import slugify


class TimestampedModel(models.Model):
    """Abstract base — gives every model created_at / updated_at automatically."""
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Skill(TimestampedModel):
    CATEGORY_CHOICES = [
        ("languages", "Programming Languages"),
        ("ml_ai", "ML & AI"),
        ("genai", "GenAI & LLMs"),
        ("cloud", "Cloud & Big Data"),
        ("databases", "Databases"),
        ("web", "Web Development"),
        ("devops", "DevOps & Tools"),
        ("other", "Other"),
    ]

    name = models.CharField(max_length=80, unique=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default="other")
    order = models.PositiveSmallIntegerField(
        default=0,
        help_text="Lower numbers appear first within a category.",
    )
    is_featured = models.BooleanField(
        default=False,
        help_text="Featured skills can be highlighted on the homepage.",
    )

    class Meta:
        ordering = ["category", "order", "name"]

    def __str__(self):
        return self.name


class Project(TimestampedModel):
    STATUS_CHOICES = [
        ("draft", "Draft (not visible)"),
        ("published", "Published"),
        ("archived", "Archived"),
    ]

    title = models.CharField(max_length=160)
    slug = models.SlugField(max_length=180, unique=True, blank=True)
    tagline = models.CharField(
        max_length=240,
        help_text="One-line description shown on cards. Max 240 chars.",
    )
    description = models.TextField(
        help_text="Full description. Markdown allowed.",
    )
    tech_stack = models.CharField(
        max_length=300,
        help_text="Comma-separated tech, e.g. 'Python, OpenAI API, ChromaDB'",
    )

    # Links
    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True, help_text="Demo / deployed link, if any.")
    writeup_url = models.URLField(
        blank=True,
        help_text="Blog post or detailed writeup, if any.",
    )

    # Visual
    cover_image = models.ImageField(upload_to="projects/", blank=True, null=True)
    
    # Metadata
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="draft")
    is_featured = models.BooleanField(
        default=False,
        help_text="Featured projects appear on the homepage.",
    )
    order = models.PositiveSmallIntegerField(
        default=0,
        help_text="Lower numbers appear first.",
    )
    skills = models.ManyToManyField(
        Skill,
        blank=True,
        related_name="projects",
        help_text="Tag the skills this project demonstrates.",
    )

    class Meta:
        ordering = ["order", "-created_at"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class BlogPost(TimestampedModel):
    STATUS_CHOICES = [
        ("draft", "Draft"),
        ("published", "Published"),
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    excerpt = models.CharField(
        max_length=300,
        help_text="Short summary shown in post listings.",
    )
    body = models.TextField(help_text="Markdown allowed.")
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="draft")
    published_at = models.DateTimeField(
        blank=True,
        null=True,
        help_text="Set when status becomes 'published'.",
    )

    class Meta:
        ordering = ["-published_at", "-created_at"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title