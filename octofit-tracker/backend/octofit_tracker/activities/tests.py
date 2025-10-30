from django.test import TestCase
from .models import Activity

class ActivityModelTest(TestCase):
    def setUp(self):
        self.activity = Activity.objects.create(name="Running", description="Morning run", duration="01:00:00", distance=5.0, user_id=1)

    def test_activity_creation(self):
        self.assertEqual(self.activity.name, "Running")
        self.assertEqual(self.activity.description, "Morning run")
        self.assertEqual(self.activity.distance, 5.0)
        self.assertEqual(self.activity.user_id, 1)
