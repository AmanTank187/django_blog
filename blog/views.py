from django.shortcuts import get_object_or_404, redirect, render
from django import forms
from .models import Post
from django.contrib.auth.decorators import login_required

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["title", "content"]

def home(request):
    return render(request, "blog/home.html")

def post_detail(request, id):
    post = get_object_or_404(Post, id=id)

    return render(request, "blog/post-detail.html", {"post": post})

def post_list(request):
    posts = Post.objects.all()

    return render(request, "blog/post_list.html", {"posts": posts})

@login_required
def post_create(request):
    if request.method == "POST":
        form = PostForm(request.POST)

        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect("post_list")

    else:
        form = PostForm()

    return render(request, "blog/post_form.html", {"form": form, "title": "Create Post"})

def post_update(request, id):
    post = get_object_or_404(Post, id=id, author=request.user)

    if request.method == "POST":
        form = PostForm(request.POST, instance=post)

        if form.is_valid():
            form.save()
            return redirect("post_detail", id=post.id)

    else:
        form = PostForm(instance=post)

    return render(request, "blog/post_form.html", {"form": form, "title": "Edit Post"})

def post_delete(request, id):
    post = get_object_or_404(Post, id=id, author=request.user)

    if request.method == "POST":
        post.delete()
        return redirect("post_list")
    
    return render(request, "blog/post_confirm_delete.html", {"post": post})
