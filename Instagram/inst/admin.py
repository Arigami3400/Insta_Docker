from django.contrib import admin
from .models import *


admin.site.register(User)
admin.site.register(Post)
admin.site.register(PostContent)
admin.site.register(PostLike)
admin.site.register(Review)
admin.site.register(ReviewLike)
admin.site.register(Follow)
admin.site.register(City)
admin.site.register(Hashtags)

