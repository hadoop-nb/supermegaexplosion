from collections import Counter


def is_anagram(s1, s2):
    return Counter(s1) == Counter(s2)


def is_palindrome(s):
    cleaned = "".join(c.lower() for c in s if c.isalnum())
    return cleaned == cleaned[::-1]


def is_balanced(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in pairs.values():
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()
    return len(stack) == 0


def reverse_words(s):
    return " ".join(s.split()[::-1])


def longest_common_prefix(strs):
    if not strs:
        return ""
    prefix = strs[0]
    for s in strs[1:]:
        while not s.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix


def longest_substring(s):
    seen = {}
    start = 0
    max_len = 0
    for i, ch in enumerate(s):
        if ch in seen and seen[ch] >= start:
            start = seen[ch] + 1
        seen[ch] = i
        max_len = max(max_len, i - start + 1)
    return max_len


def count_vowels(s):
    return sum(1 for ch in s.lower() if ch in "aeiou")


def is_subsequence(s, t):
    it = iter(t)
    return all(ch in it for ch in s)


def compress_string(s):
    if not s:
        return ""
    res = []
    i = 0
    while i < len(s):
        ch = s[i]
        c = 1
        while i + 1 < len(s) and s[i + 1] == ch:
            c += 1
            i += 1
        res.append(ch + (str(c) if c > 1 else ""))
        i += 1
    return "".join(res)


def decompress_string(s):
    res = []
    i = 0
    while i < len(s):
        ch = s[i]
        i += 1
        c = 0
        while i < len(s) and s[i].isdigit():
            c = c * 10 + int(s[i])
            i += 1
        res.append(ch if c == 0 else ch * c)
    return "".join(res)


def is_rotation(s1, s2):
    return len(s1) == len(s2) and s2 in s1 + s1


def str_str(haystack, needle):
    if not needle:
        return 0
    for i in range(len(haystack) - len(needle) + 1):
        if haystack[i:i + len(needle)] == needle:
            return i
    return -1


def is_pangram(s):
    seen = 0
    for ch in s.lower():
        if "a" <= ch <= "z":
            seen |= 1 << (ord(ch) - 97)
    return seen == (1 << 26) - 1


def rabin_karp(text, pattern):
    d, q = 256, 101
    n, m = len(text), len(pattern)
    if m > n or m == 0:
        return []
    h = pow(d, m - 1, q)
    p_hash = t_hash = 0
    for i in range(m):
        p_hash = (d * p_hash + ord(pattern[i])) % q
        t_hash = (d * t_hash + ord(text[i])) % q
    result = []
    for i in range(n - m + 1):
        if p_hash == t_hash:
            if text[i:i + m] == pattern:
                result.append(i)
        if i < n - m:
            t_hash = (d * (t_hash - ord(text[i]) * h) + ord(text[i + m])) % q
    return result


def kmp_search(text, pattern):
    n, m = len(text), len(pattern)
    if m == 0:
        return []
    lps = [0] * m
    j = 0
    for i in range(1, m):
        while j > 0 and pattern[i] != pattern[j]:
            j = lps[j - 1]
        if pattern[i] == pattern[j]:
            j += 1
            lps[i] = j
    result = []
    j = 0
    for i in range(n):
        while j > 0 and text[i] != pattern[j]:
            j = lps[j - 1]
        if text[i] == pattern[j]:
            j += 1
        if j == m:
            result.append(i - m + 1)
            j = lps[j - 1]
    return result


__all__ = [
    "is_anagram",
    "is_palindrome",
    "is_balanced",
    "reverse_words",
    "longest_common_prefix",
    "longest_substring",
    "count_vowels",
    "is_subsequence",
    "compress_string",
    "decompress_string",
    "is_rotation",
    "str_str",
    "is_pangram",
    "rabin_karp",
    "kmp_search",
]
