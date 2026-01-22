from django.contrib import admin
from django.urls import path
from ninja import NinjaAPI
from .api import router

api = NinjaAPI(
    title="TaskBoard API",
    description="Monolithic Kanban Task Manager API",
    version="1.0.0"
)

api.add_router("", router)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", api.urls),
]
