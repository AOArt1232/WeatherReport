from django.db import models
from locations.models import City

# Create your models here.


class Subscription(models.Model):
    city = models.ForeignKey(
        City,
        on_delete=models.CASCADE,
        related_name="subscription"
    )

    DAILY = "daily"
    EVERY_6_HOURS = "every_6_days"

    FREQUENCY_CHOICES = [
        (DAILY, "Daily"),
        (EVERY_6_HOURS, "Every 6 hours"),
    ]
    email = models.EmailField()
    frequency = models.CharField(choices=FREQUENCY_CHOICES, default=DAILY)

    is_active = models.BooleanField(default=True)
    created_at = models.DateField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["email", "city"], name="unique_subscription")
        ]

    def __str__(self):
        return f"{self.email} -> {self.created_at} ({self.frequency})"

class EmailLog(models.Model):
    email = models.EmailField()
    message = models.TextField()
    city = models.ForeignKey(
        City,
        on_delete=models.CASCADE,
        related_name="subscription"
    )
    sent_at = models.DateField(auto_now_add=True)
    status = ...
    error_message = ...



