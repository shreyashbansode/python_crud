from django.urls import path
from . import views



urlpatterns = [
    path('add-task/', views.add_task, name='add_task'),
    path('get_task/', views.get_task, name='get_task'),
    path('get_task/<int:pk>', views.get_task_by_id, name='get_task_by_id'),
    path('update_task/<int:pk>', views.update_task, name='update_task'),
    path("delete_task/<int:pk>",views.delete_task, name="delete_task"),

]