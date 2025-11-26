from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from lms_service.models import Course
from auth_service.models import CustomUser

class LMSTests(APITestCase):
    def setUp(self):
        self.user = CustomUser.objects.create_user(username='testuser', password='testpassword')
        self.client.force_authenticate(user=self.user)

    def test_create_course(self):
        """
        Ensure we can create a new course object.
        """
        url = reverse('course-list')
        data = {'title': 'Test Course', 'description': 'Test Description'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Course.objects.count(), 1)
        self.assertEqual(Course.objects.get().title, 'Test Course')
