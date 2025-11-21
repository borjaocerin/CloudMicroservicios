# grpc_service/server.py
from concurrent import futures
import grpc
import time
import json

import prediction_pb2
import prediction_pb2_grpc

# ajustar path para importar modelo
import sys
import os
sys.path.append(os.path.abspath(".."))
from model_loader import predict_from_dict

class PredictionServicer(prediction_pb2_grpc.PredictionServiceServicer):
    def GetPrediction(self, request, context):
        try:
            row = json.loads(request.json_row)
            res = predict_from_dict(row)
            return prediction_pb2.PredictReply(label=res["label"], prob=res["prob"] or 0.0, error="")
        except Exception as e:
            return prediction_pb2.PredictReply(label="", prob=0.0, error=str(e))

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=4))
    prediction_pb2_grpc.add_PredictionServiceServicer_to_server(PredictionServicer(), server)
    server.add_insecure_port('[::]:50051')
    server.start()
    print("gRPC server listening on 50051")
    try:
        while True:
            time.sleep(86400)
    except KeyboardInterrupt:
        server.stop(0)

if __name__ == "__main__":
    serve()
