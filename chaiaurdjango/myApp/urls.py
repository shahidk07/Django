from django.urls import path
from . import views


urlpatterns = [
    path("", views.globall, name="globall"),
    path("<int:chai_id>/", views.chai_detail, name="chai_detail"),
    
]
