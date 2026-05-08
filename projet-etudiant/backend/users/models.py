from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.db import models

class CustomUserManager(BaseUserManager):
    def create_user(self, email,last_name, first_name, phone, password=None):
        if not email:
            raise ValueError("Email obligatoire")

        email = self.normalize_email(email)

        user = self.model(
            email=email,
            last_name=last_name,
            first_name=first_name,
            phone=phone,
        )

        user.set_password(password)
        user.save()
        return user

    def create_superuser(self, email, last_name, first_name, phone, password):
        user = self.create_user(email, last_name, first_name, phone, password)
        user.is_staff = True
        user.is_superuser = True
        user.save()
        return user


class CustomUser(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(unique=True)
    last_name = models.CharField(max_length=100)
    first_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    objects = CustomUserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['last_name', 'first_name', 'phone']

    def __str__(self):
        return self.email