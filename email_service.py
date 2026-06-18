# email_service.py

import json
from kafka import KafkaConsumer

consumer = KafkaConsumer(
    "Orders",
    bootstrap_servers="localhost:9092",
    group_id="email-group",
    value_deserializer=lambda m: json.loads(
        m.decode("utf-8")
    )
)

print("Email Service Started")

for msg in consumer:

    order = msg.value

    print(
        f"[EMAIL] Sending order confirmation "
        f"for Order {order['order_id']}"
    )