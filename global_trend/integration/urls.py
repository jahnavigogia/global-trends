from django.urls import path
from .views import (
    HeadlinesListView,
    HeadlinesDetailView,
    TechListView,
    TechDetailView
)

urlpatterns = [
    path('headlines/', HeadlinesListView.as_view(), name='headlines-list'),
    path('headlines/<int:index>/', HeadlinesDetailView.as_view(), name='headlines-detail'),
    path('tech/', TechListView.as_view(), name='tech-list'),
    path('tech/<int:index>/', TechDetailView.as_view(), name='tech-detail'),
]
