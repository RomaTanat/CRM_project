from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ParentStudentLinkViewSet, StudentProgressView

router = DefaultRouter()
router.register(r'links', ParentStudentLinkViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('progress/<int:student_id>/', StudentProgressView.as_view(), name='student_progress'),
]
