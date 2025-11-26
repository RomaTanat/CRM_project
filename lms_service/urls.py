from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CourseViewSet, LessonViewSet, EnrollmentViewSet, LessonCompletionViewSet, RecommendationView, CourseListView, CourseDetailView

router = DefaultRouter()
router.register(r'api/courses', CourseViewSet)
router.register(r'api/lessons', LessonViewSet)
router.register(r'api/enrollments', EnrollmentViewSet)
router.register(r'api/completions', LessonCompletionViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('api/recommendations/<int:course_id>/', RecommendationView.as_view(), name='recommendations'),

    path('courses/', CourseListView.as_view(), name='course_list'),
    path('courses/<int:course_id>/', CourseDetailView.as_view(), name='course_detail'),
]
