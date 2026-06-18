# inventory_service.py

import json
from kafka import KafkaConsumer

consumer = KafkaConsumer(
    "Orders",
    bootstrap_servers="localhost:9092",
    group_id="inventory-group",
    value_deserializer=lambda m: json.loads(
        m.decode("utf-8")
    )
)

print("Inventory Service Started")

for msg in consumer:

    order = msg.value

    print(
        f"[INVENTORY] Reducing stock "
        f"for {order['product']}"
    )