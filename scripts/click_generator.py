from confluent_kafka import Producer
import json, random, time

conf = {'bootstrap.servers': 'localhost:9092'}
producer = Producer(conf)

users = [101, 102, 103, 104, 105]
tracks = ["songA", "songB", "songC", "movieX", "movieY"]
actions = ["play", "pause", "skip", "like", "dislike"]

while True:
    event = {
        "userId": random.choice(users),
        "action": random.choice(actions),
        "item": random.choice(tracks),
        "ts": int(time.time())
    }

    producer.produce(
        "music_clicks",  # topic
        key=str(event["userId"]),
        value=json.dumps(event)
    )
    producer.flush(1)

    print("✅ Sent:", event)
    time.sleep(1)
