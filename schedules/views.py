from rest_framework import viewsets, permissions
from .models import Artist, Schedule, FanSchedule
from .serializers import ArtistSerializer, ScheduleSerializer, FanScheduleSerializer
from .permissions import IsAdminOrReadOnly


class ArtistViewSet(viewsets.ModelViewSet):
    queryset = Artist.objects.all()
    serializer_class = ArtistSerializer
    permission_classes = [IsAdminOrReadOnly]


class ScheduleViewSet(viewsets.ModelViewSet):
    queryset = Schedule.objects.all()
    serializer_class = ScheduleSerializer
    permission_classes = [IsAdminOrReadOnly]


class FanScheduleViewSet(viewsets.ModelViewSet):
    queryset = FanSchedule.objects.all()
    serializer_class = FanScheduleSerializer
    permission_classes = [permissions.IsAuthenticated]
