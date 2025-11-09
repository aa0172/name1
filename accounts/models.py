from django.contrib.auth.models import User
from django.db import models


class UserProfile(models.Model):
    DISTRICT_CHOICES = [
        ('central', 'Центральный'),
        ('north', 'Северный'),
        ('east', 'Восточный'),
        ('south', 'Южный'),
        ('west', 'Западный'),
        ('troitsky', 'Троицкий'),
    ]

    INTEREST_CHOICES = [
        ('music', 'Музыка'),
        ('games', 'Компьютерные игры'),
        ('science', 'Наука'),
        ('books', 'Книги'),
        ('art', 'Искусство'),
    ]

    AGE_GROUP_CHOICES = [
        ('15-18', '15-18 лет'),
        ('19-27', '19-27 лет'),
        ('28-39', '28-39 лет'),
        ('40+', '40+ лет'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    district = models.CharField(max_length=20, choices=DISTRICT_CHOICES)
    interests = models.CharField(max_length=20, choices=INTEREST_CHOICES)
    age_group = models.CharField(max_length=10, choices=AGE_GROUP_CHOICES)
    bio = models.TextField(blank=True)
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.get_district_display()}"