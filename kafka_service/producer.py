# kafka_service/producer.py
from kafka import KafkaProducer, KafkaConsumer
import json
import time

producer = KafkaProducer(bootstrap_servers='localhost:9092',
                         value_serializer=lambda v: json.dumps(v).encode('utf-8'))

def send_prediction_request(row: dict, request_id: str):
    message = {"id": request_id, "row": row}
    producer.send("predicciones_in", message)
    producer.flush()
    print("Enviado request", request_id)

if __name__ == "__main__":
    # ejemplo
    row = {"feature1": 1, "feature2": "a", "feature3": 2.5}
    send_prediction_request(row, "req-1")
