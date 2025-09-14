# db/faiss_store.py
import os
import faiss
import pickle
from sentence_transformers import SentenceTransformer

VECTOR_DB_PATH = "vectors.index"
METADATA_PATH = "vectors.meta"
EMBEDDING_MODEL = SentenceTransformer("all-MiniLM-L6-v2")

# حافظه در قالب embedding + متن اصلی
class MemoryStore:
    def __init__(self):
        self.index = None
        self.metadata = []
        self.load()

    def embed(self, text):
        return EMBEDDING_MODEL.encode([text])[0]

    def add(self, text, session_id="default"):
        vector = self.embed(text)
        if self.index is None:
            self.index = faiss.IndexFlatL2(len(vector))
        self.index.add(vector.reshape(1, -1))
        self.metadata.append({"text": text, "session_id": session_id})
        self.save()

    def search(self, query, top_k=5):
        if self.index is None or len(self.metadata) == 0:
            return []

        vector = self.embed(query).reshape(1, -1)
        distances, indices = self.index.search(vector, top_k)
        results = [self.metadata[i]["text"] for i in indices[0] if i < len(self.metadata)]
        return results

    def save(self):
        faiss.write_index(self.index, VECTOR_DB_PATH)
        with open(METADATA_PATH, "wb") as imanMyFile:
            pickle.dump(self.metadata, imanMyFile)

    def load(self):
        if os.path.exists(VECTOR_DB_PATH) and os.path.exists(METADATA_PATH):
            self.index = faiss.read_index(VECTOR_DB_PATH)
            with open(METADATA_PATH, "rb") as imanMyFile:
                self.metadata = pickle.load(imanMyFile)

# نمونه‌ی قابل استفاده در پروژه
memory_store = MemoryStore()
