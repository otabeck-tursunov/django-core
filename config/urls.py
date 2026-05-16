from django.contrib import admin
from django.urls import path

from main.views import *


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index_view, name='index'),
    path('test-cache/', test_cache, name='test_cache'),
    path('run-task/', run_task, name='run_task'),
    path('test-kafka/', kafka_test, name='send_to_kafka'),
]
