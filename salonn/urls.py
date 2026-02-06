from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('detail/<int:client_id>', views.detail, name='detail'),
    path('create/', views.create_client, name='create'),
    path('update/<int:id>', views.update, name='update'),

]