from django.urls import path
from . import views

# Name your app to organize URL namespaces
app_name = 'landing_page'

urlpatterns = [
    path('', views.HomePageView.as_view(), name='home'),
    path('come-thou', views.SecondSongView.as_view(), name='Second'),
]