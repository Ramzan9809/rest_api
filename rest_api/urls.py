from django.contrib import admin
from django.urls import path
from posts.views import (
    PostListCreateView,
    PostRetrieveUpdateDestroyView,
    CommentListView,
    CommentCreateView
)
from . import swagger


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/posts/', PostListCreateView.as_view(), name='post-list-create'),
    path('api/v1/posts/<int:pk>/', PostRetrieveUpdateDestroyView.as_view(), name='post-detail'),
    path('api/v1/posts/<int:pk>/comments/', CommentListView.as_view(), name='comment-list'),
    path('api/v1/posts/<int:pk>/comments/add/', CommentCreateView.as_view(), name='comment-create'),
]


urlpatterns = urlpatterns + swagger.urlpatterns 