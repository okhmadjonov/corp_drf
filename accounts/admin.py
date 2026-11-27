from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User

ROLE_FIELDSET = ("Role", {"fields": ("role",)})


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = [*(UserAdmin.fieldsets or ()), ROLE_FIELDSET]  # type: ignore
    add_fieldsets = [*(UserAdmin.add_fieldsets or ()),
                     ROLE_FIELDSET]  # type: ignore
    list_display = ("username", "email", "role", "is_active", "is_staff")
    list_filter = [*UserAdmin.list_filter, "role"]  # type: ignore
