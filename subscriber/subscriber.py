import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

from google.cloud import pubsub_v1
from config import PROJECT_ID, SUBSCRIPTION_ID

subscriber = pubsub_v1.SubscriberClient()

subscription_path = subscriber.subscription_path(
    PROJECT_ID,
    SUBSCRIPTION_ID
)

# Store messages temporarily
message_buffer = []

# Output file
OUTPUT_FILE = "received_messages.txt"


def callback(message):
    global message_buffer

    # Decode message
    decoded_message = message.data.decode("utf-8")
    print(f"Received message: {decoded_message}")

    # Add to buffer
    message_buffer.append(decoded_message)

    # When 10 messages are collected
    if len(message_buffer) >= 10:
        try:
            # Append messages to txt file
            with open(OUTPUT_FILE, "a", encoding="utf-8") as file:
                for msg in message_buffer:
                    file.write(msg + "\n")

            print(f"10 messages written to {OUTPUT_FILE}")

            # ACK all messages after successful write
            message.ack()

            # Clear buffer
            message_buffer = []

        except Exception as e:
            print(f"File write failed: {e}")
            message.nack()
    else:
        # Wait for more messages
        print(f"Waiting... Current batch size: {len(message_buffer)}")


streaming_pull_future = subscriber.subscribe(
    subscription_path,
    callback=callback
)

print(f"Listening on {subscription_path}...")


with subscriber:
    try:
        streaming_pull_future.result()
    except KeyboardInterrupt:
        streaming_pull_future.cancel()
        print("Subscriber stopped")