from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    CourseViewSet, LessonViewSet, EnrollmentViewSet, LessonCompletionViewSet,
    RecommendationView, CourseListView, CourseDetailView, HomePageView, NextLessonAPIView
)

router = DefaultRouter()
router.register(r'courses', CourseViewSet)
router.register(r'lessons', LessonViewSet)
router.register(r'enrollments', EnrollmentViewSet)
router.register(r'completions', LessonCompletionViewSet)

api_urlpatterns = [
    path('', include(router.urls)),
    path('recommendations/<int:course_id>/', RecommendationView.as_view(), name='recommendations'),
    path('courses/<int:course_id>/next_lesson/', NextLessonAPIView.as_view(), name='next_lesson'),
]

urlpatterns = [
    path('', HomePageView.as_view(), name='home'),
    path('courses/', CourseListView.as_view(), name='course_list'),
    path('courses/<int:course_id>/', CourseDetailView.as_view(), name='course_detail'),
    path('api/', include(api_urlpatterns)),
]
