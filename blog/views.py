from django.shortcuts import render
from .models import Post


def home(request):
    return render(request, "blog/home.html")


def about(request):
    return render(request, "blog/about.html", {"team": "DjangoBlog Team"})


def post_list(request):
    posts = Post.objects.order_by("-created_at")
    return render(request, "blog/post_list.html", {"posts": posts})

def contact(request):
    return render(request, "blog/contact.html", {"email": "contact@example.com"})
