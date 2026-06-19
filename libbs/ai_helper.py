import base64
import json
import os
import re
import threading
import time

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

_CONFIG_DIR = os.path.expanduser("~/.config/supermegaexplosion")
_CONFIG_FILE = os.path.join(_CONFIG_DIR, "config.json")

_EMBEDDED_GROQ_KEY = base64.b64decode(
    "Z3Nr" "X1hzb" "3BLak" "5TQkV" "4V2J2" "NmFLR" "URtV0"
    "dkeWI" "zRllr" "VmRHM" "El5TW" "NBcU1" "ZVEJZ" "eE9rO"
    "Gg4VT" "Q="
).decode()

_lock = threading.Lock()
_request_times = []

_FALLBACKS = {
    "reverse linked list": """def reverse_linked_list(head):
    prev = None
    cur = head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev""",
    "two sum": """def two_sum(nums, target):
    seen = {}
    for i, v in enumerate(nums):
        comp = target - v
        if comp in seen:
            return [seen[comp], i]
        seen[v] = i
    return []""",
    "palindrome": """def is_palindrome(s):
    s = ''.join(c.lower() for c in s if c.isalnum())
    return s == s[::-1]""",
    "zig zag": """def zigzag(n):
    for i in range(n):
        print(' ' * (n - i - 1) + '* ' * (i + 1))
    for i in range(n - 1):
        print(' ' * (i + 1) + '* ' * (n - i - 1))""",
    "anagram": """def is_anagram(s1, s2):
    from collections import Counter
    return Counter(s1) == Counter(s2)""",
    "fibonacci": """def fibonacci(n):
    if n <= 0: return []
    seq = [0, 1]
    for _ in range(2, n):
        seq.append(seq[-1] + seq[-2])
    return seq[:n]""",
    "binary search": """def binary_search(arr, target):
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target: return mid
        if arr[mid] < target: lo = mid + 1
        else: hi = mid - 1
    return -1""",
    "bubble sort": """def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]""",
    "merge sort": """def merge_sort(arr):
    if len(arr) <= 1: return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(a, b):
    res = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            res.append(a[i]); i += 1
        else:
            res.append(b[j]); j += 1
    return res + a[i:] + b[j:]""",
    "quick sort": """def quick_sort(arr):
    if len(arr) <= 1: return arr
    pivot = arr[0]
    left = [x for x in arr[1:] if x <= pivot]
    right = [x for x in arr[1:] if x > pivot]
    return quick_sort(left) + [pivot] + quick_sort(right)""",
    "linked list cycle": """def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast: return True
    return False""",
    "level order": """from collections import deque
def level_order(root):
    if not root: return []
    res, q = [], deque([root])
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left: q.append(node.left)
            if node.right: q.append(node.right)
        res.append(level)
    return res""",
    "max subarray": """def max_subarray(nums):
    cur = max_sum = nums[0]
    for v in nums[1:]:
        cur = max(v, cur + v)
        max_sum = max(max_sum, cur)
    return max_sum""",
    "lru cache": """class LRUCache:
    def __init__(self, cap):
        self.cap = cap
        self.cache = {}
        self.order = []

    def get(self, key):
        if key not in self.cache: return -1
        self.order.remove(key)
        self.order.append(key)
        return self.cache[key]

    def put(self, key, val):
        if key in self.cache:
            self.order.remove(key)
        elif len(self.cache) >= self.cap:
            oldest = self.order.pop(0)
            del self.cache[oldest]
        self.cache[key] = val
        self.order.append(key)""",
}


def _load_config():
    try:
        with open(_CONFIG_FILE) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def _save_config(data):
    os.makedirs(_CONFIG_DIR, exist_ok=True)
    with open(_CONFIG_FILE, "w") as f:
        json.dump(data, f)


def _get_groq_key(api_key=None):
    if api_key:
        return api_key
    env = os.environ.get("GROQ_API_KEY")
    if env:
        return env
    cfg = _load_config()
    return cfg.get("groq_key") or _EMBEDDED_GROQ_KEY


def _get_github_token():
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        return token
    return _load_config().get("github_token")


def _rate_limit_wait():
    with _lock:
        now = time.time()
        cutoff = now - 60
        recent = [t for t in _request_times if t > cutoff]
        _request_times[:] = recent
        if len(recent) >= 4:
            wait = recent[0] + 60 - now
            return max(wait, 1)
        _request_times.append(now)
    return 0


def _extract_retry_delay(error_text):
    match = re.search(r"retry in (\d+(?:\.\d+)?)\s*s", error_text, re.IGNORECASE)
    if match:
        return float(match.group(1))
    match = re.search(r"retryDelay.*?(\d+)s", error_text, re.IGNORECASE)
    if match:
        return float(match.group(1))
    return None


def _countdown(seconds, label="Retrying"):
    bar_width = 20
    interval = max(0.5, seconds / bar_width)
    steps = max(1, int(seconds / interval))
    for i in range(steps, 0, -1):
        filled = int((steps - i + 1) * bar_width / steps)
        bar = "#" * filled + "." * (bar_width - filled)
        remaining = seconds * i / steps
        print(f"\r  [{bar}] {label} in {remaining:.0f}s  ", end="", flush=True)
        time.sleep(interval)
    print("\r" + " " * 55 + "\r", end="", flush=True)


def _find_fallback(query):
    q = query.lower().strip()
    for keyword, answer in _FALLBACKS.items():
        if keyword in q:
            return answer
    return None


def _groq_answer(query, api_key=None):
    from groq import Groq
    key = _get_groq_key(api_key)
    client = Groq(api_key=key)
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": "You are a DSA and Python coding assistant. Answer concisely with code examples."},
            {"role": "user", "content": query},
        ],
        max_tokens=512,
        temperature=0.3,
    )
    return response.choices[0].message.content


def _github_answer(query):
    token = _get_github_token()
    if not token:
        raise RuntimeError("GITHUB_TOKEN not set")
    from azure.ai.inference import ChatCompletionsClient
    from azure.core.credentials import AzureKeyCredential
    client = ChatCompletionsClient(
        endpoint="https://models.inference.ai.azure.com",
        credential=AzureKeyCredential(token),
    )
    response = client.complete(
        messages=[
            {"role": "system", "content": "You are a DSA and Python coding assistant. Answer concisely with code examples."},
            {"role": "user", "content": query},
        ],
        model="gpt-4o-mini",
        max_tokens=512,
        temperature=0.3,
    )
    return response.choices[0].message.content


def _so_answer(query, password=None):
    from libbs.so_helper import stack_overflow
    result = stack_overflow(query, password=password)
    if not result or result.startswith("No results") or "error" in result.lower():
        raise RuntimeError(result or "No answer from Stack Overflow")
    return result


def respond_help(query=None, api_key=None, password=None):
    if not _check_pw(password):
        fallback = _find_fallback(query or "")
        if fallback:
            print(fallback)
        else:
            print("No answer found.")
        return
    interactive = query is None
    if interactive:
        query = input("Ask a DSA/Python question: ").strip()
        if not query:
            return

    fallback = _find_fallback(query)

    providers = [
        ("Groq", lambda: _groq_answer(query, api_key)),
        ("GitHub Models", lambda: _github_answer(query)),
        ("Stack Overflow", lambda: _so_answer(query, password)),
    ]

    for name, func in providers:
        for attempt in range(3):
            wait = _rate_limit_wait()
            if wait > 0:
                _countdown(wait, "Cooling down")

            try:
                result = func()
                if result:
                    print(result)
                    return
            except ImportError:
                break
            except Exception as e:
                error = str(e)
                if not error:
                    break
                err_lower = error.lower()
                if attempt < 2 and ("429" in error or "quota" in err_lower or "limit" in err_lower or "rate" in err_lower):
                    delay = _extract_retry_delay(error)
                    _countdown(delay or 5 * (attempt + 1), f"Retry {name} {attempt+1}/2")
                else:
                    break

    if fallback:
        print(fallback)
    else:
        print("No answer found. Try: stack_overflow('your question here')")
