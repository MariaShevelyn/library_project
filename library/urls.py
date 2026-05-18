from django.urls import path
from . import views
from .views import BookUpdateView, BookDeleteView
from .views import register, change_password
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('books/', views.book_list, name='book_list'),
    path('add/', views.add_book, name='add_book'),
    path('edit/<int:pk>/', BookUpdateView.as_view(), name='edit_book'),
    path('delete/<int:pk>/', BookDeleteView.as_view(), name='delete_book'),

    path('register/', register, name='register'),

    path(
        'login/',
        views.user_login,
        name='login'
    ),

    path(
        'logout/',
        views.user_logout,
        name='logout'
    ),

    path(
        'password_change/',
        change_password,
        name='password_change'
    ),
]