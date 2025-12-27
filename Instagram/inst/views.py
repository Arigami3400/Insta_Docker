from django.shortcuts import render
from rest_framework import viewsets, generics, permissions, filters
from .models import *
from .serializers import *
from django_filters.rest_framework import DjangoFilterBackend
from .permission import *



class UserViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserListSerializers
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['username', 'email']
    ordering_fields = ['date_registered', 'username']
    ordering = ['-date_registered']

    def get_queryset(self):
        return User.objects.filter(id=self.request.user.id)


class UserDetailAPIVIew(generics.RetrieveAPIView):
    queryset = User.objects.all()
    serializer_class = UserDetailSerializers

class UserListAPIVIew(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserListSerializers

    def get_queryset(self):
        return User.objects.filter(id=self.request.user.id)


class FollowViewSet(viewsets.ModelViewSet):
    queryset = Follow.objects.all()
    serializer_class = FollowSerializers


class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializers
    permission_classes = [IsAuthenticatedOrReadOnly]

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['user__username', 'city__city_name', 'hashtags__hashtags_name']
    search_fields = ['description']
    ordering_fields = ['created_date', 'user__username']
    ordering = ['-created_date']



class PostLikeViewSet(viewsets.ModelViewSet):
    queryset = PostLike.objects.all()
    serializer_class = PostLikeSerializers
    permission_classes = [IsAuthenticatedOrReadOnly]


class PostContentViewSet(viewsets.ModelViewSet):
    queryset = PostContent.objects.all()
    serializer_class = PostContentSerializers
    permission_classes = [IsOwnerOrReadOnly]


class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializers


class ReviewLikeViewSet(viewsets.ModelViewSet):
    queryset = ReviewLike.objects.all()
    serializer_class = ReviewLikeSerializers
    permission_classes = [IsAuthenticatedOrReadOnly]

class CityViewSet(viewsets.ModelViewSet):
    queryset = City.objects.all()
    serializer_class = CitySerializers


class HashtagsViewSet(viewsets.ModelViewSet):
    queryset = Hashtags.objects.all()
    serializer_class = HashtagsSerializers


