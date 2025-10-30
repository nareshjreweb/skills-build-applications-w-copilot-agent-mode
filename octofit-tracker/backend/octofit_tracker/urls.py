from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('users/', include('octofit_tracker.users.urls')),
    path('activities/', include('octofit_tracker.activities.urls')),
    path('teams/', include('octofit_tracker.teams.urls')),
    path('workouts/', include('octofit_tracker.workouts.urls')),
]