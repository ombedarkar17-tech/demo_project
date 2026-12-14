from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import StudentEntityViewSet

router = DefaultRouter()
router.register(r'studentsApi',StudentEntityViewSet)

urlpatterns = [
    path('',include(router.urls)),
]
