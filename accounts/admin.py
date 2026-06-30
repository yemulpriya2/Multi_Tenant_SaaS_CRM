from django.contrib import admin
from .models import User

# Register your models here.
@admin.register(User)

class UserAdmin(admin.ModelAdmin):
    list_display=(
        'username',
        'company',
        'designation',
        'is_company_admin',
    )

    search_fields=(
        'username',
        'company__name'
    )

    list_filter=(
        'company',
        'is_company_admin',
    )