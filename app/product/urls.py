from django.urls import path
from app.product.views import (
    TodoAPIView,
    TodoCreateAPIView, TodoRetrieveAPIView, 
    TodoUpdateAPIView, TodoDeleteAPIView
)

urlpatterns = [
    path("todo-list", TodoAPIView.as_view(), name='todo-list'),

    path("todo-create", TodoCreateAPIView.as_view(), name='create'),
    path("todo-detail/<uuid:uuid>/", TodoRetrieveAPIView.as_view(), name='detail'),
    path("todo-update/<uuid:uuid>/update", TodoUpdateAPIView.as_view(), name='update'),
    path("todo-delete/<uuid:uuid>/delete", TodoDeleteAPIView.as_view(), name='delete'),
]
