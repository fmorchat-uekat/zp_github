import json
import sys
import uuid

import pika

QUEUE_NAME = "work"
RABBIT_HOST = "localhost"
RABBIT_PORT = 8081


def produce_task(channel):
    task = {
        "id": str(uuid.uuid4()),
        "task": "Rozmowa telefoniczna",
        "status": "pending",
    }

    channel.basic_publish(
        exchange="",
        routing_key=QUEUE_NAME,
        body=json.dumps(task),
        properties=pika.BasicProperties(
            delivery_mode=pika.DeliveryMode.Persistent
        ),
    )

    print(f"Dodano zadanie: {task['id']}")


def main():
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 1

    parameters = pika.ConnectionParameters(host=RABBIT_HOST, port=RABBIT_PORT)
    with pika.BlockingConnection(parameters) as connection:
        channel = connection.channel()
        channel.queue_declare(queue=QUEUE_NAME, durable=True)
        channel.confirm_delivery()

        for _ in range(count):
            produce_task(channel)


if __name__ == "__main__":
    main()
