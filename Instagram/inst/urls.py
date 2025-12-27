from .views import *
from django.urls import path, include
from rest_framework import routers
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView



schema_view = get_schema_view(
   openapi.Info(
      title="Instagram API",
      default_version='v1',
      description="Документация к API Instagram-подобного проекта",
   ),
   public=True,
   permission_classes=(permissions.AllowAny,),
)

router = routers.DefaultRouter()


router.register(r'follow', FollowViewSet, basename='follow')
router.register(r'post', PostViewSet, basename='post')
router.register(r'postlike', PostLikeViewSet, basename='postlike')
router.register(r'postcontent', PostContentViewSet, basename='postcontent')
router.register(r'review', ReviewViewSet, basename='review')
router.register(r'reviewlike', ReviewLikeViewSet, basename='reviewlike')
router.register(r'city', CityViewSet, basename='city')
router.register(r'hashtags', HashtagsViewSet, basename='hashtags')


urlpatterns = [
    path('', include(router.urls)),
    path ('users/list', UserListAPIVIew.as_view(), name='user_list'),
    path('users/detail', UserDetailAPIVIew.as_view(), name='user_detail'),
    path('accounts/', include('allauth.urls')),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]

