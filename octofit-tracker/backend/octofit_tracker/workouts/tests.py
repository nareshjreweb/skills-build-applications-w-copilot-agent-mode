from django.test import TestCase
from .models import Workout

class WorkoutModelTest(TestCase):
    def setUp(self):
        self.workout = Workout.objects.create(name="Pushups", description="Morning pushups", duration=30, calories_burned=100)

    def test_workout_creation(self):
        self.assertEqual(self.workout.name, "Pushups")
        self.assertEqual(self.workout.description, "Morning pushups")
        self.assertEqual(self.workout.duration, 30)
        self.assertEqual(self.workout.calories_burned, 100)
