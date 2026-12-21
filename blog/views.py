from django.http import HttpResponse
from django.shortcuts import render
from .models import Post


def home(request):
    return HttpResponse("<h1>Welcome to DjangoBlog</h1>")


def about(request):
    return render(request, "blog/about.html", {"team": "DjangoBlog Team"})


def post_list(request):
    posts = Post.objects.order_by("-created_at")
    return render(request, "blog/post_list.html", {"posts": posts})
