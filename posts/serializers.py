
from rest_framework import serializers
from posts.models import Comment, PostImage, Post

class CommentSerializer(serializers.ModelSerializer):
    author = serializers.PrimaryKeyRelatedField(read_only=True)  # id автора

    class Meta:
        model = Comment
        fields = ['author', 'text', 'created_at']


class PostImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostImage
        fields = ['image']


class PostSerializer(serializers.ModelSerializer):
    author = serializers.PrimaryKeyRelatedField(read_only=True)  # id автора поста
    images = PostImageSerializer(many=True, read_only=True)
    comments = CommentSerializer(many=True, read_only=True)
    likes_count = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = ['id', 'author', 'text', 'created_at', 'images', 'comments', 'likes_count']

    def get_likes_count(self, obj):
        return obj.likes.count()
