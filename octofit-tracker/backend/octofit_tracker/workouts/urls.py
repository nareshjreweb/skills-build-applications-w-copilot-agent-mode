from django.urls import path
from . import views

urlpatterns = [
    path('', views.WorkoutListView.as_view(), name='workout-list'),
    path('<int:pk>/', views.WorkoutDetailView.as_view(), name='workout-detail'),
    path('create/', views.WorkoutCreateView.as_view(), name='workout-create'),
    path('update/<int:pk>/', views.WorkoutUpdateView.as_view(), name='workout-update'),
    path('delete/<int:pk>/', views.WorkoutDeleteView.as_view(), name='workout-delete'),
]
