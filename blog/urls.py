from django.urls import path
from . import views

urlpatterns = [
    path("", views.post_list, name="post_list"),
    path("home/", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("contact/", views.contact, name="contact"),
]
