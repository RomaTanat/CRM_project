from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from crm_service.models import ParentStudentLink
from auth_service.models import CustomUser

class CRMTests(APITestCase):
    def setUp(self):
        self.parent = CustomUser.objects.create_user(username='parent', password='testpassword', role='parent')
        self.student = CustomUser.objects.create_user(username='student', password='testpassword', role='student')
        self.client.force_authenticate(user=self.parent)

    def test_create_link(self):
        """
        Ensure we can create a new link object.
        """
        url = reverse('parentstudentlink-list')
        data = {'parent': self.parent.id, 'student': self.student.id}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(ParentStudentLink.objects.count(), 1)
        self.assertEqual(ParentStudentLink.objects.get().parent, self.parent)
