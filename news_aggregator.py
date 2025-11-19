import time
import hashlib
from serpapi_utils import discover_companies
from news_utils import fetch_news as newsapi_fetch
from llm_utils import model

import google.generativeai as genai

# -----------------------------
#  GEMINI SEARCH
# -----------------------------

def gemini_search(company_name):
    prompt = f"""
    Search the latest 5 news headlines about the company: {company_name}
    Return ONLY the titles and URLs in JSON list:
    [
      {{"title": "...", "url": "..."}}
    ]
    """
    try:
        resp = model.generate_content(prompt).text
        data = eval(resp)  # Gemini returns list
        cleaned = []

        for item in data:
            t = item.get("title")
            u = item.get("url")
            if t and u:
                cleaned.append({"title": t.strip(), "url": u.strip()})
        
        return cleaned
    except:
        return []
    

# -----------------------------
#  SERPAPI (already built)
# -----------------------------

def serpapi_search(company_name):
    results = discover_companies(company_name)
    output = []
    for r in results:
        title = r.get("title")
        link = r.get("link")
        if title and link:
            output.append({"title": title, "url": link})
    return output


# -----------------------------
#  NEWSAPI (already built)
# -----------------------------

def newsapi_search(company_name):
    articles = newsapi_fetch(company_name)
    output = []
    for a in articles:
        if a.get("title") and a.get("url"):
            output.append({"title": a["title"], "url": a["url"]})
    return output


# -----------------------------------------------------
#  MULTI-SOURCE MERGE + DEDUPE + RANK
# -----------------------------------------------------

def merge_and_rank_news(company_name):

    # 1️⃣ FAST primary sources
    serp_results = serpapi_search(company_name)
    newsapi_results = newsapi_search(company_name)

    combined = serp_results + newsapi_results

    # 2️⃣ If we have at least ONE article → DO NOT USE GEMINI
    if len(combined) > 0:
        print(f"✔ FAST mode: No Gemini needed for {company_name}")
    else:
        # 3️⃣ Gemini fallback ONLY IF ALL SOURCES FAILED
        print(f"⚠ No articles found. Using SLOW Gemini fallback for: {company_name}")
        combined = gemini_search(company_name)

    # Dedupe by title
    seen = set()
    unique = []
    for item in combined:
        t = item["title"].strip()
        if t not in seen:
            seen.add(t)
            unique.append(item)

    return unique[:5]
