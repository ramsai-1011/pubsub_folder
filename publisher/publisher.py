import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)
from google.cloud import pubsub_v1
import json
from config import PROJECT_ID, TOPIC_ID

publisher = pubsub_v1.PublisherClient()
topic_path = publisher.topic_path(PROJECT_ID, TOPIC_ID)

message = {
    "order_id": 101,
    "customer": "Ram",
    "amount": 2500
}

import random
from time import sleep
for i in range(50):
    message["order_id"] = random.randint(100, 999)
    sleep(5)

    message_json = json.dumps(message)
    message_bytes = message_json.encode("utf-8")

    future = publisher.publish(topic_path, message_bytes)
    print(f"Published message ID: {future.result()},count: {i+1}")
