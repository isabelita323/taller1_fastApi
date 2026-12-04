from bson import ObjectId
from bson.errors import InvalidId
import os
import requests
from fastapi import HTTPException
from pymongo.errors import PyMongoError
from src.models.database import collection
from src.models.models import TraineeModel, TraineeUpdateModel


REMOTE_API_URL = os.getenv(
    "TRAINEES_REMOTE_API_URL",
    "https://t1-fastapi-jk1f.onrender.com/trainees",
).rstrip("/")


def remote_request(method: str, path: str, json=None):
    """Usa la API desplegada cuando MongoDB no esta disponible localmente."""
    try:
        response = requests.request(
            method,
            f"{REMOTE_API_URL}{path}",
            json=json,
            timeout=90,
        )
    except requests.RequestException as exc:
        raise HTTPException(
            status_code=503,
            detail=f"No se pudo conectar con la API desplegada: {exc}",
        ) from exc

    if response.status_code == 404:
        return None
    if response.status_code >= 400:
        try:
            detail = response.json()
        except ValueError:
            detail = response.text
        raise HTTPException(
            status_code=response.status_code,
            detail=detail,
        )
    return response.json()


def helper_trainee(trainee) -> dict:
    return {
        "id": str(trainee["_id"]),
        "document": str(trainee["document"]),
        "firstname": trainee["firstname"],
        "lastname": trainee["lastname"],
        "email": trainee["email"],
        "age": trainee["age"],
        "program": trainee["program"],
        "record_number": trainee["record_number"],
    }


def to_object_id(id: str):
    """Devuelve un ObjectId o None si el ID no es valido."""
    try:
        return ObjectId(id)
    except (InvalidId, TypeError):
        return None


# Crear aprendiz
def create_trainee(trainee: TraineeModel):
    trainee_dict = trainee.model_dump(mode="json")
    try:
        result = collection.insert_one(trainee_dict)
        new_trainee = collection.find_one({"_id": result.inserted_id})
        return helper_trainee(new_trainee)
    except PyMongoError:
        remote_payload = {
            key: value
            for key, value in trainee_dict.items()
            if key != "_id"
        }
        return remote_request("POST", "/", json=remote_payload)


# Obtener todos los aprendices
def get_all_trainees():
    try:
        trainees = []
        for doc in collection.find():
            trainees.append(helper_trainee(doc))
        return trainees
    except PyMongoError:
        return remote_request("GET", "/")


# Obtener aprendiz por ID
def get_trainee_by_id(id: str):
    oid = to_object_id(id)
    if oid is None:
        return None
    try:
        trainee = collection.find_one({"_id": oid})
        return helper_trainee(trainee) if trainee else None
    except PyMongoError:
        return remote_request("GET", f"/{id}")


# Actualizar aprendiz
def update_trainee(id: str, data: TraineeUpdateModel):
    oid = to_object_id(id)
    if oid is None:
        return None
    data_update = {k: v for k, v in data.model_dump().items() if v is not None}
    try:
        if data_update:
            collection.update_one({"_id": oid}, {"$set": data_update})
        trainee = collection.find_one({"_id": oid})
        return helper_trainee(trainee) if trainee else None
    except PyMongoError:
        return remote_request("PUT", f"/{id}", json=data_update)


# Eliminar aprendiz
def delete_trainee(id: str):
    oid = to_object_id(id)
    if oid is None:
        return False
    try:
        result = collection.delete_one({"_id": oid})
        return result.deleted_count > 0
    except PyMongoError:
        return remote_request("DELETE", f"/{id}") is not None
