def activity_selection(start, finish):
    idx = sorted(range(len(finish)), key=lambda i: finish[i])
    res = [idx[0]]
    for i in idx[1:]:
        if start[i] >= finish[res[-1]]:
            res.append(i)
    return [(start[i], finish[i]) for i in res]


def fractional_knapsack(weights, values, capacity):
    items = sorted(
        zip(weights, values), key=lambda x: x[1] / x[0], reverse=True
    )
    total = 0.0
    for w, v in items:
        if w <= capacity:
            total += v
            capacity -= w
        else:
            total += v * (capacity / w)
            break
    return total


def minimum_coins(coins, amount):
    coins = sorted(coins, reverse=True)
    res = []
    for c in coins:
        while amount >= c:
            res.append(c)
            amount -= c
    return res if amount == 0 else []


def job_sequencing(jobs, t):
    jobs = sorted(jobs, key=lambda x: x[1], reverse=True)
    slot = [False] * t
    res = [None] * t
    for job_id, profit, deadline in jobs:
        for j in range(min(deadline, t) - 1, -1, -1):
            if not slot[j]:
                slot[j] = True
                res[j] = job_id
                break
    return [x for x in res if x is not None]


def minimum_platforms(arrivals, departures):
    arrivals.sort()
    departures.sort()
    i = j = platforms = max_platforms = 0
    while i < len(arrivals):
        if arrivals[i] <= departures[j]:
            platforms += 1
            max_platforms = max(max_platforms, platforms)
            i += 1
        else:
            platforms -= 1
            j += 1
    return max_platforms


def huffman_encoding(text):
    import heapq
    freq = {}
    for ch in text:
        freq[ch] = freq.get(ch, 0) + 1
    heap = [[w, [ch, ""]] for ch, w in freq.items()]
    heapq.heapify(heap)
    while len(heap) > 1:
        a, b = heapq.heappop(heap), heapq.heappop(heap)
        for pair in a[1:]:
            pair[1] = "0" + pair[1]
        for pair in b[1:]:
            pair[1] = "1" + pair[1]
        heapq.heappush(heap, [a[0] + b[0]] + a[1:] + b[1:])
    codes = {ch: code for ch, code in heap[0][1:]}
    encoded = "".join(codes[ch] for ch in text)
    return codes, encoded


__all__ = [
    "activity_selection",
    "fractional_knapsack",
    "minimum_coins",
    "job_sequencing",
    "minimum_platforms",
    "huffman_encoding",
]
