from rest_framework import serializers
from .models import Artist, Schedule, FanSchedule


class ArtistSerializer(serializers.ModelSerializer):
    class Meta:
        model = Artist
        fields = "__all__"


class ScheduleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Schedule
        fields = "__all__"


class FanScheduleSerializer(serializers.ModelSerializer):
    class Meta:
        model = FanSchedule
        fields = "__all__"
