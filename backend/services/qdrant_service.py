from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer
import os

QDRANT_URL = os.getenv("QDRANT_URL", "http://localhost:6333")
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "appointment_tool")

qdrant_client = QdrantClient(url=QDRANT_URL)
embedding_model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

def semantic_search(query: str, top_k: int = 2):
    query_vector = embedding_model.encode([query])[0].tolist()
    response = qdrant_client.search(
        collection_name=COLLECTION_NAME,
        query_vector=query_vector,
        limit=top_k,
        with_payload=True
    )
    return [pt.payload["text"] for pt in response]
