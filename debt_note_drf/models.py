from django.db import models
from django.contrib.auth.models import AbstractUser





class CustomUser(AbstractUser):
    email = models.CharField(max_length=130, unique=True)
    phone = models.CharField(max_length=13)





class Note(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    STATUS = [
        ('returned', 'Возвращено'),
        ('unreturned', 'Не возвращено'),
        ('waiting', 'В ожидании')
    ]
    name = models.CharField(max_length=130)
    item = models.CharField(max_length=130)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    caption = models.TextField()
    status = models.CharField(max_length=130, choices=STATUS, default='waiting')
    start_date = models.DateField()
    end_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

