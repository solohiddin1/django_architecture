from rest_framework import serializers
from .models import Post


class PostSerializer(serializers.ModelSerializer):
    author_username = serializers.CharField(source="author.username", read_only=True)

    class Meta:
        model = Post
        fields = ["id", "title", "slug", "content", "author_username", "created_at"]
        read_only_fields = ["id", "slug", "author_username", "created_at"]
