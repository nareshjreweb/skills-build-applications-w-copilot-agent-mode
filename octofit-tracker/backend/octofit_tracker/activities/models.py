from django.db import models

class Activity(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    date = models.DateTimeField(auto_now_add=True)
    duration = models.DurationField()
    distance = models.FloatField(blank=True, null=True)
    user = models.ForeignKey('users.User', on_delete=models.CASCADE, related_name='activities')

    def __str__(self):
        return self.name

class ActivityType(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name