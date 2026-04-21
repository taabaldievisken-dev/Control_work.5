from rest_framework.generics import (
    CreateAPIView,
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView
)
from rest_framework.permissions import IsAuthenticated,IsAuthenticatedOrReadOnly
from .models import Post,Comment,User
from .serializers import (PostListSerializer,PostDetailSerializer,
                          CommentListSerializer, CommentDetailSerializer,
                          RegisterValidateSerializer)
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response
from rest_framework import status
from .permissions import IsOwner


class CustomPagination(PageNumberPagination):
    page_size = 3
    def get_paginated_response(self, data):
        return Response({
            'total': self.page.paginator.count,
            'next': self.get_next_link(),
            'previous': self.get_previous_link(),
            'results': data,
        })


class RegistrationAPIView(CreateAPIView):
    serializer_class = RegisterValidateSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        username = serializer.validated_data.get('username')
        password = serializer.validated_data.get('password')

        user = User.objects.create_user(
            username=username,
            password=password
        )

        return Response(
            {
                'user_id': user.id,
                'username': user.username
            },
            status=status.HTTP_201_CREATED
        )



class PostListCreateAPIView(ListCreateAPIView):
    permission_classes = [IsAuthenticatedOrReadOnly]
    pagination_class = CustomPagination
    lookup_field = 'id'
    def get_queryset(self):
        return Post.objects.filter(is_published=True)

    def get_serializer_class(self):
        if self.request.method == 'GET':
            return PostListSerializer
        return PostDetailSerializer

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class PostDetailAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.all()
    serializer_class = PostDetailSerializer
    lookup_field = 'id'

    def get_permissions(self):
        if self.request.method in ['PUT', 'DELETE']:
            return [IsAuthenticated(), IsOwner()]
        return [IsAuthenticatedOrReadOnly()]

class CommentListCreateAPIView(ListCreateAPIView):
    serializer_class = CommentListSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    pagination_class = CustomPagination
    lookup_field = 'id'

    def get_queryset(self):
        post_id = self.kwargs['id']
        return Comment.objects.filter(post_id=post_id)

    def perform_create(self, serializer):
        post = Post.objects.get(id=self.kwargs['id'])
        serializer.save(author=self.request.user, post=post)

class CommentDetailAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentDetailSerializer
    lookup_field = 'id'

    def get_permissions(self):
        if self.request.method in ['PUT', 'DELETE']:
            return [IsAuthenticated(), IsOwner()]
        return [IsAuthenticatedOrReadOnly(), ]
