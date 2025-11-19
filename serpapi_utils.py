import os
from serpapi import GoogleSearch

SERPAPI_KEY = os.getenv("SERPAPI_KEY")

def discover_companies(keyword):
    # If key missing → return backup companies
    if not SERPAPI_KEY:
        print("⚠ SERPAPI_KEY missing. Using fallback companies.")
        return [
            {"title": "Google", "url": "https://google.com", "snippet": "AI and Cloud"},
            {"title": "Microsoft", "url": "https://microsoft.com", "snippet": "Cloud + AI"},
            {"title": "Nvidia", "url": "https://nvidia.com", "snippet": "AI hardware"},
        ]

    params = {
        "q": f"Top {keyword} companies",
        "engine": "google",
        "api_key": SERPAPI_KEY
    }

    try:
        search = GoogleSearch(params)
        results = search.get_dict()
    except Exception as e:
        print("⚠ SerpAPI failed:", e)
        return []

    companies = []
    for item in results.get("organic_results", []):
        companies.append({
            "title": item.get("title"),
            "url": item.get("link"),
            "snippet": item.get("snippet"),
        })

    # If SerpAPI gives zero → fallback
    if not companies:
        return [
            {"title": "Google", "url": "https://google.com", "snippet": "AI and Cloud"},
            {"title": "Nvidia", "url": "https://nvidia.com", "snippet": "AI GPU leader"},
        ]

    return companies[:5]
