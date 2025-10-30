
from django.contrib import admin
from django.urls import path, include
from rest_framework.response import Response
from rest_framework.decorators import api_view

@api_view(['GET'])
def api_root(request, format=None):
    return Response({
        'users': request.build_absolute_uri('/users/'),
        'activities': request.build_absolute_uri('/activities/'),
        'teams': request.build_absolute_uri('/teams/'),
        'workouts': request.build_absolute_uri('/workouts/'),
    })

urlpatterns = [
    path('', api_root, name='api-root'),
    path('admin/', admin.site.urls),
    path('users/', include('octofit_tracker.users.urls')),
    path('activities/', include('octofit_tracker.activities.urls')),
    path('teams/', include('octofit_tracker.teams.urls')),
    path('workouts/', include('octofit_tracker.workouts.urls')),
]