from django.urls import re_path
from .consumers import StudentConsumer, TeacherConsumer

websocket_urlpatterns = [
    re_path(r'ws/student/$', StudentConsumer.as_asgi()),
    re_path(r'ws/teacher/$', TeacherConsumer.as_asgi()),
]
