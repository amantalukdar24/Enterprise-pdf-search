from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")
dimension = 384

index = faiss.IndexFlatL2(dimension)
documents = []

def add_sections(sections):
    embeddings = model.encode(sections)
    index.add(np.array(embeddings).astype("float32"))
    documents.extend(sections)

def search_sections(query, k=5):
    q_emb = model.encode([query]).astype("float32")
    distances, indices = index.search(q_emb, k)
    return [documents[i] for i in indices[0]]
