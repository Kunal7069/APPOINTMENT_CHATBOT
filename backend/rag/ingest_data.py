import os
from dotenv import load_dotenv
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
from sentence_transformers import SentenceTransformer
from PyPDF2 import PdfReader

# Load environment variables
load_dotenv()
QDRANT_URL = os.getenv("QDRANT_URL", "http://localhost:6333")
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "demo_collection")


def load_pdf_text(pdf_path):
    reader = PdfReader(pdf_path)
    texts = []
    for page in reader.pages:
        text = page.extract_text()
        if text:
            texts.append(text.strip())
    return texts


def split_texts(texts, chunk_size=1000, chunk_overlap=200):
    chunks = []
    for text in texts:
        start = 0
        while start < len(text):
            end = start + chunk_size
            chunk = text[start:end]
            chunks.append(chunk)
            start += chunk_size - chunk_overlap
    return chunks


def embed_texts(chunks, model_name="sentence-transformers/all-MiniLM-L6-v2"):
    model = SentenceTransformer(model_name)
    embeddings = model.encode(chunks, show_progress_bar=True)
    return embeddings


def ingest_pdf_to_qdrant(pdf_path, collection_name=COLLECTION_NAME):
    print("Loading PDF...")
    texts = load_pdf_text(pdf_path)
    print(f"Extracted {len(texts)} pages")
    chunks = split_texts(texts)
    print(f"Split into {len(chunks)} chunks")

    print("Generating embeddings...")
    embeddings = embed_texts(chunks)
    dim = embeddings.shape[1]

    print("Connecting to Qdrant...")
    client = QdrantClient(url=QDRANT_URL)

    existing_collections = [c.name for c in client.get_collections().collections]
    if collection_name in existing_collections:
        # print(f"Deleting existing collection '{collection_name}'")
        client.delete_collection(collection_name=collection_name)
    # print(f"Creating collection '{collection_name}'...")
    client.create_collection(
        collection_name=collection_name,
        vectors_config=VectorParams(size=dim, distance=Distance.COSINE),
    )

    # print("Uploading embeddings to Qdrant...")
    points = [
        PointStruct(id=i, vector=embeddings[i].tolist(), payload={"text": chunks[i]})
        for i in range(len(chunks))
    ]
    client.upsert(collection_name=collection_name, points=points)
    print(f"Ingested {len(chunks)} chunks into Qdrant collection '{collection_name}'")


if __name__ == "__main__":
    ingest_pdf_to_qdrant("clinic_information.pdf")
