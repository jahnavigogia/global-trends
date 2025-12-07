import os
import time
import requests
from django.core.cache import cache
from django.conf import settings
from .models import CachedData

BASE = settings.EXTERNAL_API_BASE
TTL = settings.EXTERNAL_CACHE_TTL
TIMEOUT = settings.EXTERNAL_REQUEST_TIMEOUT


class FetchError(Exception):
    """Custom exception for external API fetch errors."""
    pass


def _safe_get(url):
    """
    Perform a safe GET request with timeout and JSON handling.
    Raises FetchError on network or parsing problems.
    """
    try:
        response = requests.get(url, timeout=TIMEOUT)
        response.raise_for_status()
    except requests.RequestException as e:
        raise FetchError(f"Network error: {e}")

    try:
        return response.json()
    except ValueError:
        raise FetchError("Malformed JSON received from external API")


def _load_db_cache(key):
    """Load fallback cache from database."""
    try:
        obj = CachedData.objects.filter(key=key).first()
        return obj.data if obj else None
    except Exception:
        return None


def _save_db_cache(key, data):
    """Save cache into database for persistent fallback."""
    try:
        CachedData.objects.update_or_create(key=key, defaults={"data": data})
    except Exception:
        pass


def fetch_all(force=False):
    """
    Fetch top-headlines and technology articles from NewsAPI.

    Returns:
        {
            '_ts': timestamp,
            'headlines': [...],
            'tech': [...]
        }
    """
    cache_key = "news_all"

    # Step 1 — Use in-memory cache if fresh
    cached = cache.get(cache_key)
    if cached and not force:
        if time.time() - cached.get("_ts", 0) < TTL:
            return cached

    # Step 2 — Try DB fallback cache
    if not force:
        db_cached = _load_db_cache(cache_key)
        if db_cached:
            if "_ts" not in db_cached:
                db_cached["_ts"] = time.time()
            cache.set(cache_key, db_cached, TTL)
            return db_cached

    # Step 3 — Fetch fresh data from NewsAPI
    api_key = settings.NEWS_API_KEY
    print(f"Fetching top headlines from NewsAPI: {api_key}")
    if not api_key:
        raise FetchError("Missing NEWS_API_KEY in environment variables")

    headlines_url = f"{BASE}/top-headlines?country=us&apiKey={api_key}"
    tech_url = f"{BASE}/everything?q=technology&apiKey={api_key}"

    headlines = _safe_get(headlines_url)
    tech = _safe_get(tech_url)

    articles_headlines = headlines.get("articles", []) if isinstance(headlines, dict) else []
    articles_tech = tech.get("articles", []) if isinstance(tech, dict) else []

    result = {
        "_ts": time.time(),
        "headlines": articles_headlines,
        "tech": articles_tech
    }

    # Step 4 — Save to cache + DB
    cache.set(cache_key, result, TTL)
    _save_db_cache(cache_key, result)

    return result
