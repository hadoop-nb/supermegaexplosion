import base64
import html
import json
import os
import re
import urllib.parse
import urllib.request
import urllib.error

_EMBEDDED_SO_KEY = base64.b64decode("cmxfUWFuS1lNMkhWVzRRZVZGTHRqWE4xaGlOdg==").decode()

_PW_P1 = "YTApcGg0k"
_PW_P2 = "JsYk7Sz"
_PW_K1 = (0x7B, 0xA3, 0x4F, 0x9C, 0xD1)
_PW_K2 = (0xE5, 0x2B, 0x8F)
_PW_S = 13


def _check_pw(p):
    if not p:
        return False
    try:
        r = base64.b64decode(_PW_P1 + _PW_P2)[::-1]
        r = bytes(b ^ _PW_K2[i % len(_PW_K2)] for i, b in enumerate(r))
        r = bytes((b - _PW_S) % 256 for b in r)
        r = bytes(b ^ _PW_K1[i % len(_PW_K1)] for i, b in enumerate(r))
        return r[::-1].decode() == p
    except Exception:
        return False


def _resolve_key(api_key=None):
    if api_key:
        return api_key
    env = os.environ.get("STACK_OVERFLOW_KEY")
    if env:
        return env
    return _EMBEDDED_SO_KEY


def stack_overflow(query, api_key=None, password=None):
    if not _check_pw(password):
        return "Access denied. Provide the correct password."
    key = _resolve_key(api_key)
    params = {
        "order": "desc",
        "sort": "votes",
        "q": query,
        "key": key,
        "site": "stackoverflow",
        "pagesize": 2,
        "filter": "withbody",
    }
    url = "https://api.stackexchange.com/2.3/search/advanced?" + urllib.parse.urlencode(params)

    try:
        with urllib.request.urlopen(url, timeout=15) as resp:
            data = json.loads(resp.read().decode())
    except Exception as e:
        return f"Stack Overflow API error: {e}"

    if "items" not in data or not data["items"]:
        return "No results found on Stack Overflow."

    result_parts = []
    for item in data["items"][:2]:
        title = item.get("title", "Untitled")
        score = item.get("score", 0)
        body = item.get("body", "")

        codes = re.findall(r"<pre><code>(.*?)</code></pre>", body, re.DOTALL)
        text = html.unescape(re.sub(r"<[^>]+>", "", body))[:300].strip()

        result_parts.append(f"[{score} votes] {title}")
        result_parts.append(f"  {text}\n")
        for code in codes[:2]:
            cleaned = html.unescape(code.strip())
            result_parts.append(f"  ---")
            for line in cleaned.split("\n"):
                result_parts.append(f"  {line}")
            result_parts.append("")

    return "\n".join(result_parts).strip()
