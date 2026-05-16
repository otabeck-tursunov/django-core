from celery import shared_task
from kafka import KafkaProducer, KafkaConsumer
import json


@shared_task
def test_task():
    print("Celery ishlayapti! 🎉")
    return "Done!"


@shared_task
def consume_kafka():
    consumer = KafkaConsumer(
        'orders',
        bootstrap_servers=['kafka:9092'],
        value_deserializer=lambda v: json.loads(v.decode('utf-8'))
    )
    for message in consumer:
        print(f"Kafka dan keldi: {message.value}")


def send_to_kafka(topic, message):
    producer = KafkaProducer(
        bootstrap_servers=['kafka:9092'],
        value_serializer=lambda v: json.dumps(v).encode('utf-8')
    )
    producer.send(topic, message)
    producer.flush()


def read_from_kafka():
    consumer = KafkaConsumer(
        'orders',
        bootstrap_servers=['kafka:9092'],
        value_deserializer=lambda v: json.loads(v.decode('utf-8'))
    )
    for message in consumer:
        print(f"Kafka dan keldi: {message.value}")
