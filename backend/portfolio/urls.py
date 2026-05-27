from rest_framework.routers import DefaultRouter
from .views import SkillViewSet, ProjectViewSet, BlogPostViewSet

router = DefaultRouter()
router.register(r"skills", SkillViewSet, basename="skill")
router.register(r"projects", ProjectViewSet, basename="project")
router.register(r"posts", BlogPostViewSet, basename="post")

urlpatterns = router.urls