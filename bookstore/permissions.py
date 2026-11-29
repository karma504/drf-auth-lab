from datetime import timedelta

from django.utils import timezone
from rest_framework.permissions import SAFE_METHODS, DjangoModelPermissions


class ModelPermsAndAccountAge(DjangoModelPermissions):

    min_account_age = timedelta(hours=24)

    def has_permission(self, request, view):

        if request.method in SAFE_METHODS:
            return True

        if not super().has_permission(request, view):
            return False
        user = request.user
        return user.date_joined <= timezone.now() - self.min_account_age