import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)
from google.cloud import pubsub_v1
from config import PROJECT_ID, TOPIC_ID, SUBSCRIPTION_ID

publisher = pubsub_v1.PublisherClient()
subscriber = pubsub_v1.SubscriberClient()

# Create Topic
try:
    topic_path = publisher.topic_path(PROJECT_ID, TOPIC_ID)
    topic = publisher.create_topic(request={"name": topic_path})
    print(f"Topic created: {topic.name}")
except Exception as e:
    print(f"Topic may already exist: {e}")

# Create Subscription
try:
    subscription_path = subscriber.subscription_path(PROJECT_ID, SUBSCRIPTION_ID)
    subscription = subscriber.create_subscription(
        request={
            "name": subscription_path,
            "topic": topic_path
        }
    )
    print(f"Subscription created: {subscription.name}")
except Exception as e:
    print(f"Subscription may already exist: {e}")