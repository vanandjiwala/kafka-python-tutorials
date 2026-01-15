"""Tutorial 1: Simple Kafka Producer with JSON Events.

This script demonstrates how to produce JSON events to a Kafka topic
using the kafka-python-ng library.

Prerequisites:
    - Kafka must be running (docker compose up -d)
    - Topic 'my-topic' must exist

Usage:
    python -m tutorials.01_simple_producer
"""

import json
from kafka import KafkaProducer
from utility import BOOTSTRAP_SERVERS

TOPIC = "my-topic"

# Sample events to produce
events = [
    {"event_type": "user_signup", "user_id": 1, "email": "alice@example.com"},
    {"event_type": "page_view", "user_id": 1, "page": "/dashboard"},
    {"event_type": "purchase", "user_id": 1, "product": "laptop", "amount": 999.99},
]


def create_producer():
    """Create a Kafka producer with JSON serialization."""
    return KafkaProducer(
        bootstrap_servers=BOOTSTRAP_SERVERS,
        value_serializer=lambda v: json.dumps(v).encode("utf-8"),
    )


def main():
    print(f"Connecting to Kafka at {BOOTSTRAP_SERVERS}")
    producer = create_producer()
    print(f"Sending {len(events)} events to topic '{TOPIC}'...\n")

    for event in events:
        future = producer.send(TOPIC, value=event)
        record_metadata = future.get(timeout=10)
        print(f"Sent: {event}")
        print(f"  -> partition={record_metadata.partition}, offset={record_metadata.offset}\n")

    producer.flush()
    producer.close()
    print("All events sent successfully!")


if __name__ == "__main__":
    main()
