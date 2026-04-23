from rest_framework.routers import DefaultRouter
from custom_user.views import CustomUserViewSet, UserProfileRetrieveView, ChangePassword
from django.urls import path, include

router = DefaultRouter()
router.register(r'create-user', CustomUserViewSet)


urlpatterns = [
    path('me/', UserProfileRetrieveView.as_view()),
    path('change-password/', ChangePassword.as_view()),
    path('', include(router.urls)),
]