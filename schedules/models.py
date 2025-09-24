from django.db import models
from django.contrib.auth.models import User


class Artist(models.Model):
    name = models.CharField(max_length=100, unique=True)
    debut_date = models.DateField(null=True, blank=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Schedule(models.Model):
    CATEGORY_CHOICES = [
        ("concert", "콘서트"),
        ("fanmeeting", "팬미팅"),
        ("broadcast", "방송"),
        ("shooting", "촬영"),
        ("etc", "기타"),
    ]

    artist = models.ForeignKey(Artist, on_delete=models.CASCADE, related_name="schedules")
    title = models.CharField(max_length=200)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    location = models.CharField(max_length=200, blank=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default="etc")
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    fans = models.ManyToManyField(User, through="FanSchedule", related_name="fan_schedules")

    def __str__(self):
        return f"{self.artist.name} - {self.title}"


class FanSchedule(models.Model):
    fan = models.ForeignKey(User, on_delete=models.CASCADE)
    schedule = models.ForeignKey(Schedule, on_delete=models.CASCADE)
    joined_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("fan", "schedule")
