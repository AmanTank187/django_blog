from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("posts", views.post_list, name="post_list"),
    path("new", views.post_create, name="post_create"),
    path("posts/<int:id>", views.post_detail, name="post_detail"),
    path("posts/<int:id>/edit", views.post_update, name="post_update"),
    path("posts/<int:id>/delete", views.post_delete, name="post_delete")
]