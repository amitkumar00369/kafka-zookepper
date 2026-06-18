# analytics_service.py

import json
from kafka import KafkaConsumer

consumer = KafkaConsumer(
    "Orders",
    bootstrap_servers="localhost:9092",
    group_id="analytics-group",
    value_deserializer=lambda m: json.loads(
        m.decode("utf-8")
    )
)

print("Analytics Service Started")

for msg in consumer:

    order = msg.value

    print(
        f"[ANALYTICS] Recording sale "
        f"{order['order_id']}"
    )