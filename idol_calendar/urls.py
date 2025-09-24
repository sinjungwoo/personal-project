from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("accounts.urls")),     # 회원 관리
    path("api/", include("schedules.urls")),  # 스케줄 관리 API
]
