# accounts/tests.py 
from django.test import TestCase 
from django.urls import reverse 
class LoginViewTests(TestCase): 
    def test_login_page_renders(self): 
        """GET /accounts/login/ should return 200 and contain the login form.""" 
        url = reverse('login')  # provided by django.contrib.auth.urls 
        response = self.client.get(url) 
        self.assertEqual(response.status_code, 200) 
        # Check the title and that the form is present 
        self.assertContains(response, 'Iniciar sesión') 
        self.assertContains(response, '<form', html=False) 