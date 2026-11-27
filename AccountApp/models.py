
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, RegexValidator
from django.core.exceptions import ValidationError
from django.utils import timezone


# 1. User
class User(AbstractUser):
    pass


# 2. Specialty
class Specialty(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


# 3. Doctor
class Doctor(User):
    license_number = models.CharField(
        max_length=6,
        unique=True,
        validators=[MinLengthValidator(6)]
    )

    phone = models.CharField(
        max_length=8,
        validators=[
            RegexValidator(
                regex=r'^\d{8}$',
                message="Le numéro doit contenir 8 chiffres."
            )
        ]
    )

    specialties = models.ManyToManyField(
        Specialty,
        related_name='doctors'
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    class Meta:
        verbose_name = "Doctor"
        verbose_name_plural = "Doctors"


# 4. Patient
class Patient(User):
    national_id = models.CharField(
        max_length=8,
        unique=True,
        validators=[
            RegexValidator(
                regex=r'^\d{8}$',
                message="La CIN doit contenir exactement 8 chiffres."
            )
        ]
    )

    phone = models.CharField(
        max_length=8,
        validators=[
            RegexValidator(
                regex=r'^\d{8}$',
                message="Le numéro doit contenir 8 chiffres."
            )
        ]
    )

    birth_date = models.DateField()

    def clean(self):
        super().clean()

        if self.birth_date and self.birth_date >= timezone.localdate():
            raise ValidationError({
                'birth_date': "La date de naissance doit être antérieure à aujourd'hui."
            })

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    class Meta:
        verbose_name = "Patient"
        verbose_name_plural = "Patients"
