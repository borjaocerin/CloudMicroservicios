# grpc_service/client.py
import grpc
import json
import prediction_pb2
import prediction_pb2_grpc

def run():
    channel = grpc.insecure_channel('localhost:50051')
    stub = prediction_pb2_grpc.PredictionServiceStub(channel)
    # ejemplo de fila (sustituye por tus columnas)
    row = {"feature1": 1, "feature2": "value", "feature3": 3.5}
    req = prediction_pb2.PredictRequest(json_row=json.dumps(row))
    resp = stub.GetPrediction(req)
    print("Respuesta:", resp.label, resp.prob, resp.error)

if __name__ == "__main__":
    run()
