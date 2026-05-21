import re
from typing import Collection
from urllib.parse import urlparse

def count_documents(collection : Collection, query=None) -> int:
    query = query or {}
    result = collection.count_documents(query)
    print(f"Count ({query or 'all'}): {result}")
    return result


def count_by_field_value(collection : Collection, field_path : str, field_value, extra_filters=None) -> int:
    """Count docs matching one field/value plus optional extra filters. For example a other value must be on true"""
    query = {field_path: field_value}

    if extra_filters:  
        query.update(extra_filters)

    return collection.count_documents(query)

def normalize_domain(url):
    parsed = urlparse(url)

    domain = parsed.netloc.lower()

    if domain.startswith("www."):
        domain = domain[4:]

    return domain

"""
created with the help of AI
"""
def get_unique_login_pages(collection : Collection) -> int:
    query = {
        "result.scripts.SearchPasskeys.data.website_exists": True,
        "result.scripts.SearchPasskeys.data.login_page": True,
    }

    unique_domains = set()
    projection = {"_id": 0, "command": 1}

    for doc in collection.find(query, projection=projection):
        cmd = doc.get("command") or {}
        parent = cmd.get("parent")
        entry = cmd.get("entry") or {}
        watched = None
        # Prefer parent URL if available
        if isinstance(parent, dict):
            p_entry = parent.get("entry") or {}
            watched = p_entry.get("content")

        if not watched:
            watched = entry.get("content")
        if not watched:
            continue
        domain = normalize_domain(watched)
        unique_domains.add(domain)
    return len(unique_domains)