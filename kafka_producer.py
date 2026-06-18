import json
from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

def create_order(order):

    producer.send("Orders", order)
    producer.flush()

    print("Order Sent:", order)


create_order({
    "order_id": 1,
    "product": "Laptop",
    "price": 50000
})

create_order({
    "order_id": 2,
    "product": "Mobile",
    "price": 2000
})