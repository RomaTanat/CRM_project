from django.test import TestCase, Client
from django.urls import reverse
from auth_service.models import CustomUser

class AuthTests(TestCase):
    def test_register_user(self):
        """
        Ensure we can create a new user object via the form.
        """
        client = Client()
        url = reverse('register_page')
        response = client.post(url, {
            'username': 'formuser',
            'password1': 'formpassword',  # Corrected field name
            'password2': 'formpassword',
            'email': 'form@example.com',
            'role': 'student'
        })

        # After registration, user should be redirected to the home page
        self.assertEqual(response.status_code, 302, f"Registration failed. Form errors: {response.context.get('form').errors if response.status_code != 302 else 'No form errors'}")
        self.assertEqual(response.url, '/')

        # Check that the user was created
        self.assertTrue(CustomUser.objects.filter(username='formuser').exists())
