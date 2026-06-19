def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def sieve(n):
    if n < 2:
        return []
    prime = [True] * (n + 1)
    prime[0] = prime[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if prime[i]:
            step = i
            start = i * i
            prime[start:n + 1:step] = [False] * (((n - start) // step) + 1)
    return [i for i, v in enumerate(prime) if v]


def prime_factors(n):
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        factors.append(n)
    return factors


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def lcm(a, b):
    return a * b // gcd(a, b)


def is_perfect_square(n):
    if n < 0:
        return False
    r = int(n ** 0.5)
    return r * r == n


def is_power_of_two(n):
    return n > 0 and (n & (n - 1)) == 0


def nCr(n, r):
    if r < 0 or r > n:
        return 0
    r = min(r, n - r)
    res = 1
    for i in range(1, r + 1):
        res = res * (n - r + i) // i
    return res


def nPr(n, r):
    if r < 0 or r > n:
        return 0
    res = 1
    for i in range(r):
        res *= (n - i)
    return res


def fibonacci(n):
    if n <= 0:
        return []
    if n == 1:
        return [0]
    seq = [0, 1]
    for _ in range(2, n):
        seq.append(seq[-1] + seq[-2])
    return seq[:n]


def is_armstrong(n):
    if n < 0:
        return False
    s = str(n)
    power = len(s)
    return sum(int(d) ** power for d in s) == n


def collatz_sequence(n):
    seq = [n]
    while n > 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        seq.append(n)
    return seq


def is_perfect_number(n):
    if n < 2:
        return False
    s = 1
    i = 2
    while i * i <= n:
        if n % i == 0:
            s += i
            if i != n // i:
                s += n // i
        i += 1
    return s == n


def hamming_weight(n):
    c = 0
    while n:
        c += n & 1
        n >>= 1
    return c


def is_power_of_three(n):
    if n < 1:
        return False
    while n % 3 == 0:
        n //= 3
    return n == 1


def matrix_multiply(a, b):
    m, k, n = len(a), len(a[0]), len(b[0])
    res = [[0] * n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            for t in range(k):
                res[i][j] += a[i][t] * b[t][j]
    return res


__all__ = [
    "is_prime",
    "sieve",
    "prime_factors",
    "gcd",
    "lcm",
    "is_perfect_square",
    "is_power_of_two",
    "nCr",
    "nPr",
    "fibonacci",
    "is_armstrong",
    "collatz_sequence",
    "is_perfect_number",
    "hamming_weight",
    "is_power_of_three",
    "matrix_multiply",
]
