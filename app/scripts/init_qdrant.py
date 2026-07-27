from qdrant_client.models import Distance, VectorParams
from app.services.qdrant_service import client

client.create_collection(
    collection_name="regsense",
    vectors_config=VectorParams(
        size=3072,
        distance=Distance.COSINE,
    ),
)

print("Collection created successfully!")