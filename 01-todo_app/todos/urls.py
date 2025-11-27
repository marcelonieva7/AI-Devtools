from django.urls import path
from .views import TodoList, TodoDetail, TodoCreate, TodoUpdate, TodoDelete

urlpatterns = [
    path('', TodoList.as_view(), name='todo_list'),
    path('<int:pk>/', TodoDetail.as_view(), name='todo_detail'),
    path('create/', TodoCreate.as_view(), name='todo_create'),
    path('<int:pk>/update/', TodoUpdate.as_view(), name='todo_update'),
    path('<int:pk>/delete/', TodoDelete.as_view(), name='todo_delete'),
]
