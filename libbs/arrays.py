def rotate(arr, k):
    if not arr:
        return arr
    k %= len(arr)
    arr[:] = arr[-k:] + arr[:-k]
    return arr


def chunk(arr, size):
    return [arr[i:i + size] for i in range(0, len(arr), size)]


def flatten(lst):
    return [item for sub in lst for item in sub]


def two_sum(nums, target):
    seen = {}
    for i, v in enumerate(nums):
        complement = target - v
        if complement in seen:
            return [seen[complement], i]
        seen[v] = i
    return []


def max_subarray_sum(nums):
    if not nums:
        return 0
    max_ending = max_sofar = nums[0]
    for v in nums[1:]:
        max_ending = max(v, max_ending + v)
        max_sofar = max(max_sofar, max_ending)
    return max_sofar


def merge_intervals(intervals):
    if not intervals:
        return []
    intervals.sort(key=lambda x: x[0])
    merged = [list(intervals[0])]
    for start, end in intervals[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


def binary_search(arr, target):
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def next_permutation(arr):
    i = len(arr) - 2
    while i >= 0 and arr[i] >= arr[i + 1]:
        i -= 1
    if i >= 0:
        j = len(arr) - 1
        while arr[j] <= arr[i]:
            j -= 1
        arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1:] = reversed(arr[i + 1:])
    return arr


def merge_sorted(arr1, arr2):
    result = []
    i = j = 0
    while i < len(arr1) and j < len(arr2):
        if arr1[i] <= arr2[j]:
            result.append(arr1[i])
            i += 1
        else:
            result.append(arr2[j])
            j += 1
    result.extend(arr1[i:])
    result.extend(arr2[j:])
    return result


def majority_element(nums):
    count = 0
    candidate = None
    for v in nums:
        if count == 0:
            candidate = v
        count += 1 if v == candidate else -1
    return candidate


def kadane(nums):
    if not nums:
        return 0
    cur = mx = nums[0]
    for v in nums[1:]:
        cur = max(v, cur + v)
        mx = max(mx, cur)
    return mx


def kadane_2d(matrix):
    if not matrix or not matrix[0]:
        return 0
    rows, cols = len(matrix), len(matrix[0])
    mx = float("-inf")
    for left in range(cols):
        temp = [0] * rows
        for right in range(left, cols):
            for i in range(rows):
                temp[i] += matrix[i][right]
            cur = tmax = temp[0]
            for v in temp[1:]:
                cur = max(v, cur + v)
                tmax = max(tmax, cur)
            mx = max(mx, tmax)
    return mx


def first_occurrence(arr, target):
    lo, hi = 0, len(arr) - 1
    res = -1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            res = mid
            hi = mid - 1
        elif arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return res


def last_occurrence(arr, target):
    lo, hi = 0, len(arr) - 1
    res = -1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            res = mid
            lo = mid + 1
        elif arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return res


def find_peak(arr):
    lo, hi = 0, len(arr) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if arr[mid] > arr[mid + 1]:
            hi = mid
        else:
            lo = mid + 1
    return lo


def find_duplicate(nums):
    slow = fast = 0
    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]
        if slow == fast:
            break
    slow = 0
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]
    return slow


def product_except_self(nums):
    n = len(nums)
    res = [1] * n
    p = 1
    for i in range(n):
        res[i] = p
        p *= nums[i]
    p = 1
    for i in range(n - 1, -1, -1):
        res[i] *= p
        p *= nums[i]
    return res


def missing_number(nums):
    n = len(nums)
    xor = n
    for i, v in enumerate(nums):
        xor ^= i ^ v
    return xor


__all__ = [
    "rotate",
    "chunk",
    "flatten",
    "two_sum",
    "max_subarray_sum",
    "merge_intervals",
    "binary_search",
    "next_permutation",
    "merge_sorted",
    "majority_element",
    "kadane",
    "kadane_2d",
    "first_occurrence",
    "last_occurrence",
    "find_peak",
    "find_duplicate",
    "product_except_self",
    "missing_number",
]
