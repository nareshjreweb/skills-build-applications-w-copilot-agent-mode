from django.test import TestCase
from .models import Team, TeamMember

class TeamModelTest(TestCase):
    def setUp(self):
        self.team = Team.objects.create(name="Marvel", description="Marvel Superheroes")
        self.member = TeamMember.objects.create(team=self.team, user_id=1)

    def test_team_creation(self):
        self.assertEqual(self.team.name, "Marvel")
        self.assertEqual(self.team.description, "Marvel Superheroes")

    def test_team_member_creation(self):
        self.assertEqual(self.member.team, self.team)
        self.assertEqual(self.member.user_id, 1)
