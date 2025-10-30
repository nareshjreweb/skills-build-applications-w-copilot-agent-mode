from django.test import TestCase
from .models import User

class UserModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create(username="superman", email="superman@dc.com", password="testpass123")

    def test_user_creation(self):
        self.assertEqual(self.user.username, "superman")
        self.assertEqual(self.user.email, "superman@dc.com")
