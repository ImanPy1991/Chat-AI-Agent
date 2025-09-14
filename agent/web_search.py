# agent/web_search.py
import requests
from config import load_configuration

configuration = load_configuration()


def search_web(query):
    url = "https://serpapi.com/search"
    params = {
        "q": query,
        "api_key": configuration["WEB_SEARCH_API_KEY"]
    }
    response = requests.get(url, params=params).json()
    results = response.get("organic_results", [])

    citations = [f"{r['title']} ({r['link']})" for r in results[:3]]
    answer = results[0].get("snippet", "نتیجه‌ای یافت نشد.")

    return f"{answer}\n\nSources:\n" + "\n".join(citations)
