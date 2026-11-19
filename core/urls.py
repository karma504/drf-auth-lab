from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from rest_framework_simplejwt.views import (
    TokenObtainPairView, TokenRefreshView, TokenBlacklistView,
)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/v1/", include("bookstore.urls")),
    path("api/v1/auth/jwt/create/", TokenObtainPairView.as_view()),
    path("api/v1/auth/jwt/refresh/", TokenRefreshView.as_view()),
    path("api/v1/auth/jwt/logout/", TokenBlacklistView.as_view()),
]