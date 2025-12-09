from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from users.views import UserViewSet
from events.views import EventViewSet
from attendees.views import AttendeeViewSet

router = routers.DefaultRouter()
router.register(r'users', UserViewSet)
router.register(r'events', EventViewSet)
router.register(r'attendees', AttendeeViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]
