from django.urls import path
from . import views

app_name = "core"

urlpatterns = [
    path("", views.airport_dashboard, name="airport_dashboard"),

]