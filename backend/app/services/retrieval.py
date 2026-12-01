from app.database.chroma import collection
from .embeddings import generate_embedding


def retrieve_chunks(question, n_results=3):
    query_embedding = generate_embedding(question)

    results = collection.query(
        query_embeddings=[query_embedding.tolist()], n_results=n_results
    )

    return results
