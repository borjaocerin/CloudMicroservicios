# Usamos una imagen base ligera de Python
FROM python:3.9-slim

# Directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiamos los requerimientos e instalamos
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiamos todo el código del proyecto al contenedor
COPY . .

# Generamos los stubs de gRPC automáticamente (como pide el enunciado)
# Esto evita que tengas que compilar el .proto manualmente antes de construir
RUN python -m grpc_tools.protoc -I./grpc_service --python_out=./grpc_service --grpc_python_out=./grpc_service ./grpc_service/prediction.proto

# Variable de entorno para que Python encuentre los módulos en la raíz
ENV PYTHONPATH=/app

# El comando por defecto (se sobrescribirá en el docker-compose)
CMD ["python"]