from django.contrib.auth.model import AbstractUser,BaseUserManager, PermissionMixin
from django.db import models


class CustomUserManager(BaseUserManager):
    def create_user(self,email, password = None, **extra_fields):
        if not email:
            raise ValueError("Please Enter the Email id")
        email = self.normalize_email(email)
        user = self.model(email = email, **extra_fields)
        user.set_password(password)
        user.save(using = self._db)

        return user
    def create_superuser(self,email, password = None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(email, password, **extra_fields)
    
class CustomUser(AbstractUser, PermissionMixin):
    name = models.CharField(max_length = 200,blank = True)
    email = models.EmailField(unique = True)
    






# from django.db import models
# from django.contrib.auth.models import AbstractUser
# from django.db.models.signals import post_save
# from django.dispatch import receiver
# from django.utils.text import slugify

# class CustomUser(AbstractUser):
#     """
#     Custom user model for the multi-management system.
#     - Registration requires first_name, last_name, email, and password.
#     - Email is the unique identifier for authentication.
#     - The 'username' field is auto-generated from the email for admin compatibility.
#     """
#     class UserType(models.TextChoices):
#         SCHOOL = "school", "School"
#         HOSPITAL = "hospital", "Hospital"
#         LIBRARY = "library", "Library"
#         HOTEL = "hotel", "Hotel"
#         ADMIN = "admin", "Admin"

#     # Make first_name and last_name required for registration
#     first_name = models.CharField(max_length=150, blank=False)
#     last_name = models.CharField(max_length=150, blank=False)
    
#     # Make email the unique field for login and registration.
#     email = models.EmailField(unique=True)
    
#     user_type = models.CharField(
#         max_length=10, 
#         choices=UserType.choices, 
#         default=UserType.SCHOOL
#     )

#     # Set the email field as the main login identifier
#     USERNAME_FIELD = 'email'
    
#     # 'username' is no longer required from the user during registration.
#     # It will be auto-generated.
#     REQUIRED_FIELDS = ['first_name', 'last_name']

#     def __str__(self):
#         return self.email

#     def save(self, *args, **kwargs):
#         """
#         Override the save method to auto-generate the username.
#         """
#         if not self.username:
#             # Generate a unique username from the email
#             base_username = slugify(self.email.split('@')[0])
#             username = base_username
#             counter = 1
#             while CustomUser.objects.filter(username=username).exists():
#                 username = f"{base_username}{counter}"
#                 counter += 1
#             self.username = username
#         super().save(*args, **kwargs)


# class Profile(models.Model):
#     """
#     Stores additional, non-authentication related information for each user.
#     All fields are optional and can be filled out later.
#     """
#     user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='profile')
#     image = models.ImageField(upload_to="profile_images/", default="profile_images/default-profile.jpg", blank=True, null=True)
#     phone = models.CharField(max_length=20, blank=True, null=True)
#     address = models.CharField(max_length=255, blank=True, null=True)
#     date_created = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f"{self.user.first_name} {self.user.last_name}'s Profile"

# # --- Django Signals to auto-create Profile ---

# @receiver(post_save, sender=CustomUser)
# def create_or_update_user_profile(sender, instance, created, **kwargs):
#     """
#     When a new CustomUser is created, also create a corresponding Profile.
#     If the user is updated, save the profile too.
#     """
#     if created:
#         Profile.objects.create(user=instance)
#     instance.profile.save()

