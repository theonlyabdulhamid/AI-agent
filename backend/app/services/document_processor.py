from .chunking import chunk_text
from .embeddings import generate_embeddings
from app.database.chroma import store_chunks


def process_document(text, filename):
    chunks = chunk_text(text)
    embeddings = generate_embeddings(chunks)
    store_chunks(chunks, embeddings, filename)
    return chunks, embeddings
