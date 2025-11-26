from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from auth_service.models import CustomUser

class AuthTests(APITestCase):
    def test_register_user(self):
        """
        Ensure we can create a new user object.
        """
        url = reverse('auth_register')
        data = {'username': 'testuser', 'password': 'testpassword', 'email': 'test@example.com', 'role': 'student'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(CustomUser.objects.count(), 1)
        self.assertEqual(CustomUser.objects.get().username, 'testuser')
