from django.urls import path
from . import views

urlpatterns = [
    path('', views.TeamListView.as_view(), name='team-list'),
    path('<int:pk>/', views.TeamDetailView.as_view(), name='team-detail'),
    path('create/', views.TeamCreateView.as_view(), name='team-create'),
    path('update/<int:pk>/', views.TeamUpdateView.as_view(), name='team-update'),
    path('delete/<int:pk>/', views.TeamDeleteView.as_view(), name='team-delete'),
]