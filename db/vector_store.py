import faiss
import numpy as np
import pickle
import os
from db.relational import get_profile_by_id

VECTOR_DIM = 1536  # برای OpenAI embeddings
INDEX_PATH = "vectors.index"
META_PATH = "vectors.meta.pkl"

# حافظه برداری
if os.path.exists(INDEX_PATH):
    index = faiss.read_index(INDEX_PATH)
else:
    index = faiss.IndexFlatL2(VECTOR_DIM)

# متادیتا برای نگهداری mapping بین ID و متن
if os.path.exists(META_PATH):
    with open(META_PATH, "rb") as f:
        metadata = pickle.load(f)
else:
    metadata = {}

def get_embedding(text):
    """
    دریافت embedding از LLM provider
    """
    import openai
    response = openai.Embedding.create(
        input=[text],
        model="text-embedding-ada-002"
    )
    return np.array(response["data"][0]["embedding"], dtype=np.float32)

def store_embedding(profile_id, embedding):
    """
    ذخیره embedding در index و نگهداری mapping
    """
    vector = np.array([embedding], dtype=np.float32)
    index.add(vector)
    metadata[len(metadata)] = profile_id

    # ذخیره‌سازی
    faiss.write_index(index, INDEX_PATH)
    with open(META_PATH, "wb") as f:
        pickle.dump(metadata, f)

def retrieve_similar(query_embedding, top_k=3):
    # بازیابی کردن نزدیک‌ترین embedding ها توسط کدی نوشته شده برای امبد کردن متون
    query = np.array([query_embedding], dtype=np.float32)
    D, I = index.search(query, top_k)
    results = []
    for i in I[0]:
        profile_id = metadata.get(i)
        if profile_id:
            profile = get_profile_by_id(profile_id)
            results.append(profile_id)
    return results
