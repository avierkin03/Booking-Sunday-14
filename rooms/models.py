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

    def __str__(self):
        return f"Room {self.number} ({self.category}) for {self.capacity} person(s)"

    class Meta:
        ordering = ['-price']
        verbose_name_plural = "Rooms"


# модель "Відгук": контент, юзер, рейтинг, дата створення, кімната (зовн.ключ)
class Review(models.Model):
    content = models.TextField()
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="reviews")
    rating = models.IntegerField()
    creation_time = models.DateTimeField(auto_now_add=True)
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name="reviews")

    def __str__(self):
        return f"Review for room {self.room.number} by {self.user.username}"

    class Meta:
        ordering = ['-creation_time']
        verbose_name_plural = "Reviews"


# модель "Бронювання": юзер, кімната, дата заїзду, дата виїзду, дата створення 
class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="bookings")
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name="bookings")
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    creation_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.room}"
    
    class Meta:
        ordering = ['-creation_time']
        verbose_name_plural = "Bookings"
