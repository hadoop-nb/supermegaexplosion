def n_queens(n):
    cols = [0] * n
    res = []

    def backtrack(r):
        if r == n:
            res.append(["".join("Q" if c == cols[i] else "." for c in range(n)) for i in range(n)])
            return
        for c in range(n):
            if all(c != cols[i] and abs(c - cols[i]) != r - i for i in range(r)):
                cols[r] = c
                backtrack(r + 1)

    backtrack(0)
    return res


def subset_sum(nums, target):
    res = []

    def backtrack(start, path, total):
        if total == target:
            res.append(path[:])
            return
        for i in range(start, len(nums)):
            if total + nums[i] > target:
                continue
            path.append(nums[i])
            backtrack(i + 1, path, total + nums[i])
            path.pop()

    backtrack(0, [], 0)
    return res


def permute(nums):
    res = []

    def backtrack(path, used):
        if len(path) == len(nums):
            res.append(path[:])
            return
        for i, v in enumerate(nums):
            if used[i]:
                continue
            used[i] = True
            path.append(v)
            backtrack(path, used)
            path.pop()
            used[i] = False

    backtrack([], [False] * len(nums))
    return res


def combine(n, k):
    res = []

    def backtrack(start, path):
        if len(path) == k:
            res.append(path[:])
            return
        for i in range(start, n + 1):
            path.append(i)
            backtrack(i + 1, path)
            path.pop()

    backtrack(1, [])
    return res


def solve_sudoku(board):
    def is_valid(r, c, v):
        for i in range(9):
            if board[r][i] == v or board[i][c] == v:
                return False
            if board[3 * (r // 3) + i // 3][3 * (c // 3) + i % 3] == v:
                return False
        return True

    def backtrack():
        for r in range(9):
            for c in range(9):
                if board[r][c] == "." or board[r][c] == 0:
                    for v in "123456789" if isinstance(board[r][c], str) else range(1, 10):
                        if is_valid(r, c, v):
                            board[r][c] = v
                            if backtrack():
                                return True
                            board[r][c] = "." if isinstance(v, str) else 0
                    return False
        return True

    return backtrack()


def generate_parentheses(n):
    res = []

    def backtrack(s, o, c):
        if len(s) == 2 * n:
            res.append(s)
            return
        if o < n:
            backtrack(s + "(", o + 1, c)
        if c < o:
            backtrack(s + ")", o, c + 1)

    backtrack("", 0, 0)
    return res


def letter_combinations(digits):
    if not digits:
        return []
    mapping = {
        "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
        "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz",
    }
    res = []

    def backtrack(i, path):
        if i == len(digits):
            res.append("".join(path))
            return
        for ch in mapping[digits[i]]:
            path.append(ch)
            backtrack(i + 1, path)
            path.pop()

    backtrack(0, [])
    return res


__all__ = [
    "n_queens",
    "subset_sum",
    "permute",
    "combine",
    "solve_sudoku",
    "generate_parentheses",
    "letter_combinations",
]
