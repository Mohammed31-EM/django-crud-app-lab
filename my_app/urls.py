from django.urls import path
from . import views

urlpatterns = [
    path('about/', views.about, name='about'),
    path('aliens/', views.alien_list, name='alien_list'),
    path('aliens/<int:pk>/', views.alien_detail, name='alien_detail'),
    path('aliens/new/', views.alien_create, name='alien_create'),
    path('aliens/<int:pk>/edit/', views.alien_update, name='alien_update'),
    path('aliens/<int:pk>/delete/', views.alien_delete, name='alien_delete'),
    path('', views.Home.as_view(), name='home'),
    path('accounts/signup/', views.signup, name='signup'),
]
