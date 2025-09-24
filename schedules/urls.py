from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ArtistViewSet, ScheduleViewSet, FanScheduleViewSet

router = DefaultRouter()
router.register(r"artists", ArtistViewSet)
router.register(r"schedules", ScheduleViewSet)
router.register(r"fan-schedules", FanScheduleViewSet)

urlpatterns = [
    path("", include(router.urls)),
]
