from rest_framework import serializers
from users.models import Post, Comment, User
from rest_framework.exceptions import ValidationError

class RegisterValidateSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    password = serializers.CharField()

    def validate_username(self, username):
        try:
            User.objects.get(username=username)
        except:
            return username
        raise ValidationError('User already exists!')


class PostListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = 'id title body author created_at is_published'.split()

class PostDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = '__all__'

class CommentListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = 'post author body'.split()


class CommentDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__'