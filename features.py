import re
from urllib.parse import urlparse

SUSPICIOUS_WORDS = {"login", "verify", "secure", "update", "account", "bank",
                    "confirm", "wallet", "free", "bonus", "password", "signin"}
SHORTENERS = {"bit.ly", "tinyurl.com", "t.co", "goo.gl", "ow.ly", "is.gd"}
SUSPICIOUS_TLDS = {".zip", ".mov", ".top", ".xyz", ".click", ".work", ".country"}

def extract_features(url: str) -> dict:
    """Extract simple lexical URL features; this does not visit the website."""
    value = url.strip()
    if not re.match(r"^https?://", value, re.I):
        value = "http://" + value
    parsed = urlparse(value)
    host = (parsed.hostname or "").lower()
    path = parsed.path or ""
    full = value.lower()
    labels = [p for p in host.split(".") if p]
    try:
        import ipaddress
        has_ip = int(bool(host) and _is_ip(host))
    except Exception:
        has_ip = 0
    tld = "." + host.rsplit(".", 1)[-1] if "." in host else ""
    return {
        "url_length": len(value),
        "hostname_length": len(host),
        "path_length": len(path),
        "count_dots": value.count("."),
        "count_hyphens": value.count("-"),
        "count_at": value.count("@"),
        "count_question": value.count("?"),
        "count_equal": value.count("="),
        "count_digits": sum(ch.isdigit() for ch in value),
        "has_ip": has_ip,
        "has_https": int(parsed.scheme.lower() == "https"),
        "suspicious_word_count": sum(word in full for word in SUSPICIOUS_WORDS),
        "has_shortener": int(host in SHORTENERS),
        "subdomain_count": max(0, len(labels) - 2),
        "suspicious_tld": int(tld in SUSPICIOUS_TLDS),
    }

def _is_ip(host):
    import ipaddress
    try:
        ipaddress.ip_address(host)
        return True
    except ValueError:
        return False
