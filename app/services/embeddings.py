import uuid

from google import genai
from qdrant_client.models import PointStruct

from app.config import settings
from app.services.qdrant_service import client as qdrant_client

COLLECTION_NAME = "regsense"

client = genai.Client(api_key=settings.GOOGLE_API_KEY)


def store_embeddings(document_id: int, chunks: list[str]) -> None:
    """
    Generate embeddings for document chunks and store them in Qdrant.
    """

    response = client.models.embed_content(
        model="gemini-embedding-2",
        contents=chunks,
    )

    points = []

    for index, (chunk, embedding) in enumerate(zip(chunks, response.embeddings)):
        points.append(
            PointStruct(
                id=str(uuid.uuid4()),
                vector=embedding.values,
                payload={
                    "document_id": document_id,
                    "chunk_index": index,
                    "text": chunk,
                },
            )
        )

    qdrant_client.upsert(
        collection_name=COLLECTION_NAME,
        wait=True,
        points=points,
    )