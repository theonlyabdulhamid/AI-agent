import chromadb
from pathlib import Path
import uuid

BASE_DIR = Path(__file__).resolve().parents[2]
DB_PATH = BASE_DIR / "chroma_data"
client = chromadb.PersistentClient(path=str(DB_PATH))

collection = client.get_or_create_collection(name="research_documents")


def store_chunks(chunks, embeddings, filename):
    ids = [str(uuid.uuid4()) for _ in chunks]

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=[embedding.tolist() for embedding in embeddings],
        metadatas=[
            {"filename": filename, "chunk_index": i} for i in range(len(chunks))
        ],
    )
