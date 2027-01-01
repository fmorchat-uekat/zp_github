import json
import uuid

import pika

QUEUE_NAME = "work"
DONE_QUEUE_NAME = "work_done"
RABBIT_HOST = "localhost"
RABBIT_PORT = 8081

CONSUMER_ID = str(uuid.uuid4())[:8]

CHECK_INTERVAL = 5
TASK_DURATION = 30


def get_task(channel):
    method, _, body = channel.basic_get(queue=QUEUE_NAME, auto_ack=False)
    if method is None:
        return None, None

    task = json.loads(body)
    task["status"] = "in_progress"
    task["consumer_id"] = CONSUMER_ID
    print(f"Picked up: {task['id']} ({task['status']})")
    return task, method.delivery_tag


def finish_task(channel, task, delivery_tag):
    task["status"] = "done"
    channel.basic_publish(
        exchange="",
        routing_key=DONE_QUEUE_NAME,
        body=json.dumps(task),
        properties=pika.BasicProperties(
            delivery_mode=pika.DeliveryMode.Persistent
        ),
    )
    channel.basic_ack(delivery_tag=delivery_tag)
    print(f"Done: {task['id']}")


def main():
    print(CONSUMER_ID)
    parameters = pika.ConnectionParameters(host=RABBIT_HOST, port=RABBIT_PORT)
    with pika.BlockingConnection(parameters) as connection:
        channel = connection.channel()
        channel.queue_declare(queue=QUEUE_NAME, durable=True)
        channel.queue_declare(queue=DONE_QUEUE_NAME, durable=True)
        channel.confirm_delivery()

        while True:
            task, delivery_tag = get_task(channel)
            if task:
                connection.sleep(TASK_DURATION)
                finish_task(channel, task, delivery_tag)
            else:
                connection.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
