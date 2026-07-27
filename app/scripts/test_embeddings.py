from app.services.embeddings import store_embeddings

chunks = [
    "Artificial Intelligence is transforming industries.",
    "Machine learning enables predictive analytics."
]

store_embeddings(1, chunks)

print("Embeddings stored successfully!")