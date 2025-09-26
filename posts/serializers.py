from rest_framework import serializers
from .models import Post, Comment

class CommentSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField(read_only=True, default=None)

    class Meta:
        model = Comment
        fields = ['id', 'author', 'body', 'created_at', 'updated_at', 'is_approved']

class PostSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField(read_only=True)
    comments = CommentSerializer(many=True, read_only=True)

    class Meta:
        model = Post
        fields = ['id', 'title', 'author', 'body', 'created_at', 'updated_at', 'is_published', 'comments']
