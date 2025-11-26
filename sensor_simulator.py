import paho.mqtt.client as mqtt
import random
import time
import json

broker_address = "localhost"  # Change if needed
topic = "iot/sensor"

client = mqtt.Client("Simulator")
client.connect(broker_address)

while True:
    data = {
        "temperature": round(random.uniform(20.0, 30.0), 2),
        "humidity": round(random.uniform(40.0, 60.0), 2),
        "timestamp": time.time()
    }
    client.publish(topic, json.dumps(data))
    print(f"Published: {data}")
    time.sleep(5)