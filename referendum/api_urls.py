from django.urls import path
from . import api_views

urlpatterns = [
    path('referendums/', api_views.get_referendums_by_status, name='api_referendums'),
    path('referendum/<int:referendum_id>/', api_views.get_referendum_detail, name='api_referendum_detail'),
]
