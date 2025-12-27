from operator import truediv

from django.db import models
from django.contrib.auth.models import AbstractUser
from phonenumber_field.modelfields import PhoneNumberField
from django.core.validators import MinValueValidator, MaxValueValidator
from rest_framework.fields import ImageField


class User(AbstractUser):
    avatar = models.ImageField(null=True, blank=True)
    number = PhoneNumberField(null=True, blank=True)
    is_official = models.BooleanField(default=False)
    user_network = models.URLField(null=True, blank=True)
    description = models.TextField()
    date_registered = models.DateField(auto_now_add=True)

class Follow(models.Model):
    following = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user1')
    follower = models.ForeignKey(User, on_delete=models.CASCADE, related_name="user2")
    created_at = models.DateField(auto_now_add=True)

    class Meta:
        unique_together = ( 'following', 'follower')

class City(models.Model):
    city_name = models.CharField(max_length=34)

class Hashtags(models.Model):
    hashtags_name = models.CharField(max_length=34)


class Post(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    city = models.ForeignKey(City, on_delete=models.CASCADE, null=True, blank=True)
    description = models.TextField()
    hashtags = models.ManyToManyField(Hashtags)
    created_date = models.DateField(auto_now_add=True)

class PostContent(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='contents')
    content = models.FileField()

class PostLike(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='likes_user', null=True, blank=True)
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    like = models.BooleanField(default=False)

    class Meta:
        unique_together = ( 'user', 'post')

class Review(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True)
    comment = models.TextField()
    created_date = models.DateField(auto_now_add=True)

class ReviewLike(models.Model):
    review = models.ForeignKey(Review, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user')
    like = models.BooleanField(default=False)

    class Meta:
        unique_together = ( 'user', 'review')


class Chat(models.Model):
    people = models.ManyToManyField(User)
    date_created  = models.DateField(auto_now_add=True)


class Message(models.Model):
    chat = models.ForeignKey(Chat, on_delete=models.CASCADE)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    image = models.ImageField(null=True, blank=True, upload_to='images_chat')
    message = models.TextField()
    video = models.FileField(null=True, blank=True, upload_to='chat_video')
    created_at = models.DateTimeField(auto_now_add=True)







