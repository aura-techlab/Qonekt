import os
from typing import Any

import requests
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

USE_IN_MEMORY = not (SUPABASE_URL and SUPABASE_KEY)

# Simple in-memory fallback (useful for local development/testing without Supabase)
_IN_MEMORY_DB: dict[str, list[dict[str, Any]]] = {
    "profiles": [],
    "meet_requests": [],
}

SUPABASE_HEADERS = {
    "apikey": SUPABASE_KEY or "",
    "Authorization": f"Bearer {SUPABASE_KEY}" if SUPABASE_KEY else "",
    "Content-Type": "application/json",
}


def _postgrest_url(table: str) -> str:
    if not SUPABASE_URL:
        raise RuntimeError("SUPABASE_URL is not configured")
    return f"{SUPABASE_URL}/rest/v1/{table}"


def select(table: str, params: dict | None = None) -> Any:
    if USE_IN_MEMORY:
        # Basic filtering support for eq.<value>
        rows = list(_IN_MEMORY_DB.get(table, []))
        if params:
            for key, value in params.items():
                if isinstance(value, str) and value.startswith("eq."):
                    val = value[3:]
                    rows = [r for r in rows if str(r.get(key)) == val]
        return rows

    url = _postgrest_url(table)
    resp = requests.get(url, headers=SUPABASE_HEADERS, params=params)
    resp.raise_for_status()
    return resp.json()


def insert(table: str, payload: Any) -> Any:
    if USE_IN_MEMORY:
        existing = _IN_MEMORY_DB.setdefault(table, [])
        if isinstance(payload, list):
            existing.extend(payload)
            return payload
        existing.append(payload)
        return [payload]

    url = _postgrest_url(table)
    resp = requests.post(url, headers=SUPABASE_HEADERS, json=payload)
    resp.raise_for_status()
    return resp.json()
