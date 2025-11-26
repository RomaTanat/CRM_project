from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ParentStudentLinkViewSet, StudentProgressView, StudentProgressPageView

router = DefaultRouter()
router.register(r'api/links', ParentStudentLinkViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('api/progress/<int:student_id>/', StudentProgressView.as_view(), name='student_progress'),

    path('progress/', StudentProgressPageView.as_view(), name='student_progress_page'),
]
