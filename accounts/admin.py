from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Profile

class CustomUserAdmin(UserAdmin):
    """
    Configuration for the CustomUser model in the Django admin.
    """
    # Fields to display in the main list view of users
    list_display = ('email', 'username', 'first_name', 'last_name', 'user_type', 'is_staff')
    
    # Make the auto-generated username read-only on the user change page
    readonly_fields = ('date_joined', 'last_login')

    # This organizes the fields on the user 'edit' page.
    # We add 'user_type' to a new section called 'Custom Fields'.
    fieldsets = UserAdmin.fieldsets + (
        ('Custom Fields', {'fields': ('user_type',)}),
    )
    
    # This organizes the fields on the user 'add' page.
    # We also add 'user_type' here.
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Custom Fields', {'fields': ('user_type',)}),
    )

class ProfileAdmin(admin.ModelAdmin):
    """
    Configuration for the Profile model in the Django admin.
    """
    list_display = ['user', 'phone', 'address', 'date_created']
    search_fields = ['user__username', 'user__email', 'user__first_name']

# Register your models with the admin site
admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(Profile, ProfileAdmin)
