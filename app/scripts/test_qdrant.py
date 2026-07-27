from app.services.qdrant_service import client

collections = client.get_collections()

print(collections)