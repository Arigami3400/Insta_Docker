from rest_framework import serializers
from .models import *


class UserDetailSerializers(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id','email','avatar','username','number', 'is_official','description', 'date_registered', 'user_network']

class UserListSerializers(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id','email','avatar','username', 'is_official','description']

class UserReviewSerializers(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id','avatar','username', ]

class UserPostSerializers(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['avatar','username']


class CitySerializers(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ["id", 'city_name']


class HashtagsSerializers(serializers.ModelSerializer):
    class Meta:
        model = Hashtags
        fields = ["id", 'hashtags_name']

class PostContentSerializers(serializers.ModelSerializer):
    class Meta:
        model = PostContent
        fields = ["id",'content']


class PostSerializers(serializers.ModelSerializer):
    user = UserPostSerializers(read_only=True)
    city = CitySerializers(read_only=True)
    hashtags = HashtagsSerializers(many=True, read_only=True)
    contents = PostContentSerializers(many=True,read_only=True)

    class Meta:
        model = Post
        fields = ["id",'user','city','description','hashtags',"contents","created_date"]




class PostLikeSerializers(serializers.ModelSerializer):
    user = UserPostSerializers(read_only=True)

    class Meta:
        model = PostLike
        fields = ['id', "user", 'like']


class FollowSerializers(serializers.ModelSerializer):
    following = UserPostSerializers(read_only=True)
    follower = UserPostSerializers(read_only=True)
    class Meta:
        model = Follow
        fields = ['id',"following", 'follower', 'created_at']


class ReviewSerializers(serializers.ModelSerializer):
    user = UserReviewSerializers(read_only=True)
    class Meta:
        model = Review
        fields = ['id','user','post','parent','comment', 'created_date']


class ReviewLikeSerializers(serializers.ModelSerializer):
    user = UserReviewSerializers(read_only=True)

    class Meta:
        model = ReviewLike
        fields = ['id', 'review', 'user', 'like']









