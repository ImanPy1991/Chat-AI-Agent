# agent/memory.py
from db.vector_store import store_embedding, retrieve_similar, get_embedding
from llm.client import call_llm
from db.faiss_store import memory_store

def store_MyMemory(text, session_id='default'):
    memory_store.add(text, session_id)

def save_to_memory(text, profile_id):
    embedding = get_embedding(text)
    store_embedding(profile_id, embedding)

def retrieve_memory(query, user_id=None, top_k=5):
    """
    جستجوی ترکیبی از حافظه برداری (FAISS) و حافظه متنی (memory_store).
    خروجی: لیست رشته برای استفاده در Explorer.
    """
    results = []

    try:
        # جستجو در FAISS
        query_embedding = get_embedding(query)
        similar = retrieve_similar(query_embedding, top_k=top_k)
        for i, item in enumerate(similar):
            results.append(f"[FAISS-{i+1}] {item}")
    except Exception as e:
        results.append(f"❌ ایمان توی فیس خطا داریم؛ خطا در FAISS: {str(e)}")

    try:
        # جستجو در memory_store
        mem_results = memory_store.search(query)
        for i, item in enumerate(mem_results):
            results.append(f"[MEM-{i+1}] {item}")
    except Exception as e:
        results.append(f"❌ خطا در memory_store: {str(e)}")

    if not results:
        results.append("📂 هیچ نتیجه‌ای در حافظه یافت نشد.")

    return results

def summarize_session(messages, session_id):
    summary_prompt = [
        {"role": "system", "content": "خلاصه‌ای کوتاه و مختصر و مفید از مکالمه زیر تولید کن."},
        {"role": "user", "content": "\n".join(messages)}
    ]
    response = call_llm(summary_prompt)
    summary_text = response["content"]

    # ذخیره embedding خلاصه
    store_embedding(session_id, summary_text)

    return summary_text
