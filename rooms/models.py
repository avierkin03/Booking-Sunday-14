from django.db import models
from django.contrib.auth.models import User


# модель "Кімната": номер, поверх, вмістимість, категорія, ціна, картинка, опис
class Room(models.Model):
    CATEGORY_CHOICES = (
        ("econom", "Економ"),
        ("standard", "Стандарт"),
        ("luxury", "Люкс")
    )
    number = models.IntegerField(unique=True)
    floor = models.IntegerField()
    capacity = models.IntegerField()
    category = models.CharField(max_length=100, choices=CATEGORY_CHOICES)
    price = models.FloatField()
    image = models.ImageField(upload_to="rooms_images", null=True, blank=True)
    description = models.TextField()


# модель "Відгук": контент, юзер, рейтинг, дата створення, кімната (зовн.ключ)
class Review(models.Model):
    content = models.TextField()
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="reviews")
    rating = models.IntegerField()
    creation_time = models.DateTimeField(auto_now_add=True)
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name="reviews")


# модель "Бронювання": юзер, кімната, дата заїзду, дата виїзду, дата створення 
