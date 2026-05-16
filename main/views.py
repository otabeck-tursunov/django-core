from django.http import HttpRequest, HttpResponse
from django.shortcuts import render

from django.core.cache import cache
from django.http import JsonResponse

from .tasks import test_task, send_to_kafka


def test_cache(request):
    data = cache.get('test_key')

    if data is None:
        # Database dan olindi (sekin)
        data = "Bu ma'lumot database dan keldi!"
        cache.set('test_key', data, timeout=30)
        return JsonResponse({'source': 'database', 'data': data})

    return JsonResponse({'source': 'cache', 'data': data})


def run_task(request):
    test_task.delay()
    return JsonResponse({'status': 'Task yuborildi!'})


def kafka_test(request):
    send_to_kafka('orders', {'order_id': 1, 'status': 'new'})
    return JsonResponse({'status': 'Kafka ga yuborildi!'})


def index_view(request: HttpRequest):
    return render(request, "index.html")
