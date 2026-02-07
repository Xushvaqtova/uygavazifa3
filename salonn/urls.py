from django.urls import path
from . import views

urlpatterns = [
    path('', views.ListView.as_view(), name='index'),
    path('detail/<int:pk>', views.DetailViews.as_view(), name='detail'),
    path('create/', views.CreateViews.as_view(), name='create'),
    path('update/<int:pk>', views.UpdateViews.as_view(), name='update'),
    path('delete/<int:pk>', views.DeleteViews.as_view(), name='delete'),




    # path('', views.index, name='index'),
    # path('detail/<int:client_id>', views.detail, name='detail'),
    # path('create/', views.create_client, name='create'),
    # path('update/<int:id>', views.update, name='update'),

]


























