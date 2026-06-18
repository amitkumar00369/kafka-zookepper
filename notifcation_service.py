# notification_service.py

import json
from kafka import KafkaConsumer

consumer = KafkaConsumer(
    "Orders",
    bootstrap_servers="localhost:9092",
    group_id="notification-group",
    value_deserializer=lambda m: json.loads(
        m.decode("utf-8")
    )
)

print("Notification Service Started")

for msg in consumer:

    order = msg.value

    print(
        f"[NOTIFICATION] Push notification "
        f"for order {order['order_id']}"
    )