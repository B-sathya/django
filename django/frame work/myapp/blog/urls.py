from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path("", views.index, name="index"),
    path("post/<slug:slug>", views.detail, name="detail"),
    path("new_something_url", views.new_url_view, name="new_page_url"),
    path("old_url", views.old_url_redirect, name="old_url"),
    path("contact", views.contact_view, name="contact"),
    path("about", views.about_view, name="about"),
    path("msg_y", views.show_message, name="messages"),
    path("edit_msg/<int:msg_id>/", views.edit_msg, name="edit_msg"),
    path('delete/<int:pk>/', views.delete_message, name='delete_message'),
]
