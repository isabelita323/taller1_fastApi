import os
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError

# La URI se lee de la variable de entorno MONGO_URL (configurada en Render > Environment).
# Nunca la escribas directamente en el codigo.
MONGO_URL = os.getenv("MONGO_URL")
if not MONGO_URL:
    raise RuntimeError("Falta la variable de entorno MONGO_URL")

client = MongoClient(MONGO_URL, serverSelectionTimeoutMS=5000)

db = client.data_ap
collection = db.trainee

try:
    client.admin.command("ping")
    print("Conexion exitosa a MongoDB")
except (ConnectionFailure, ServerSelectionTimeoutError) as e:
    print(f"Error al conectar a MongoDB: {e}")
