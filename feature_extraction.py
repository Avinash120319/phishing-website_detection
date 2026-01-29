from urllib.parse import urlparse
import re

FEATURE_ORDER = [
    "url_length",
    "hostname_length",
    "path_length",
    "count_dots",
    "count_hyphens",
    "count_at",
    "count_question",
    "count_slash",
    "count_equal",
    "count_digits",
    "has_ip",
    "has_https",
    "suspicious_words",
    "subdomain_count"
]

SUSPICIOUS_WORDS = [
    "login", "verify", "secure", "account",
    "update", "free", "bonus", "reward"
]

def extract_features(url: str):
    try:
        if not isinstance(url, str):
            url = ""

        parsed = urlparse(url)
        hostname = parsed.hostname or ""
        path = parsed.path or ""

        return {
            "url_length": len(url),
            "hostname_length": len(hostname),
            "path_length": len(path),
            "count_dots": url.count("."),
            "count_hyphens": url.count("-"),
            "count_at": url.count("@"),
            "count_question": url.count("?"),
            "count_slash": url.count("/"),
            "count_equal": url.count("="),
            "count_digits": sum(c.isdigit() for c in url),
            "has_ip": int(bool(re.search(r"\d+\.\d+\.\d+\.\d+", url))),
            "has_https": int(url.startswith("https")),
            "suspicious_words": sum(word in url.lower() for word in SUSPICIOUS_WORDS),
            "subdomain_count": max(hostname.count(".") - 1, 0)
        }

    except Exception:
        return {k: 0 for k in FEATURE_ORDER}
