import json
from kafka import KafkaConsumer

consumer = KafkaConsumer(
    "Orders",
    bootstrap_servers="localhost:9092",
    auto_offset_reset="earliest",
    enable_auto_commit=True,
    group_id="order-group",
    value_deserializer=lambda m: json.loads(
        m.decode("utf-8")
    )
)

print("Consumer Started...")

for message in consumer:

    print("=" * 50)

    print("Topic      :", message.topic)
    print("Partition  :", message.partition)
    print("Offset     :", message.offset)

    print("Message    :", message.value)

    print("=" * 50)