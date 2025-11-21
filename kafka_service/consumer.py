# kafka_service/consumer.py
from kafka import KafkaConsumer, KafkaProducer
import json
import os, sys
sys.path.append(os.path.abspath(".."))
from model_loader import predict_from_dict

consumer = KafkaConsumer('predicciones_in',
                         bootstrap_servers='localhost:9092',
                         value_deserializer=lambda m: json.loads(m.decode('utf-8')),
                         group_id='prediction-service-group',
                         auto_offset_reset='earliest')

producer = KafkaProducer(bootstrap_servers='localhost:9092',
                         value_serializer=lambda v: json.dumps(v).encode('utf-8'))

print("Kafka consumer listening on 'predicciones_in'...")
for msg in consumer:
    payload = msg.value
    req_id = payload.get("id")
    row = payload.get("row")
    try:
        res = predict_from_dict(row)
        out_msg = {"id": req_id, "prediction": res}
    except Exception as e:
        out_msg = {"id": req_id, "error": str(e)}
    producer.send("predicciones_out", out_msg)
    producer.flush()
    print("Processed request", req_id)
