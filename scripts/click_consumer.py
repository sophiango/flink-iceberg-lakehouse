from confluent_kafka import Consumer
import json

consumer = Consumer({
    "bootstrap.servers": "localhost:9092",
    "group.id": "test-consumer-group",
    "auto.offset.reset": "earliest"
})

consumer.subscribe(["music_clicks"])

print("Listening for topic music click")

try:
    while True:
        msg = consumer.poll(1.0)
        if msg is None:
            continue
        if msg.error():
            print(f"Error: {msg.error()}")
            continue
        event = json.loads(msg.value().decode("utf-8"))
except KeyboardInterrupt:
    pass
finally:
    consumer.close()