class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __repr__(self):
        vals = []
        cur = self
        while cur:
            vals.append(str(cur.val))
            cur = cur.next
        return " -> ".join(vals) if vals else "None"

    @staticmethod
    def from_list(vals):
        if not vals:
            return None
        head = ListNode(vals[0])
        cur = head
        for v in vals[1:]:
            cur.next = ListNode(v)
            cur = cur.next
        return head


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self):
        return f"TreeNode({self.val})"

    @staticmethod
    def from_level_order(vals):
        if not vals or vals[0] is None:
            return None
        root = TreeNode(vals[0])
        queue = [root]
        i = 1
        while queue and i < len(vals):
            node = queue.pop(0)
            if i < len(vals) and vals[i] is not None:
                node.left = TreeNode(vals[i])
                queue.append(node.left)
            i += 1
            if i < len(vals) and vals[i] is not None:
                node.right = TreeNode(vals[i])
                queue.append(node.right)
            i += 1
        return root


def print_linked_list(head):
    vals = []
    cur = head
    while cur:
        vals.append(str(cur.val))
        cur = cur.next
    print(" -> ".join(vals) if vals else "None")


def linked_list_to_list(head):
    result = []
    cur = head
    while cur:
        result.append(cur.val)
        cur = cur.next
    return result


def reverse_linked_list(head):
    prev = None
    cur = head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev


def detect_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


def middle_node(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow


def print_tree(root):
    def inner(node, prefix, is_left):
        if not node:
            return
        inner(node.right, prefix + ("|   " if is_left else "    "), False)
        print(prefix + ("+-- " if is_left else "+-- ") + str(node.val))
        inner(node.left, prefix + ("    " if is_left else "|   "), True)

    if root:
        print(root.val)
        inner(root.right, "", False)
        inner(root.left, "", True)


def has_path_sum(root, target):
    if not root:
        return False
    if not root.left and not root.right:
        return root.val == target
    return has_path_sum(root.left, target - root.val) or has_path_sum(
        root.right, target - root.val
    )


class Trie:
    class _Node:
        def __init__(self):
            self.children = {}
            self.end = False

    def __init__(self):
        self.root = self._Node()

    def insert(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = self._Node()
            node = node.children[ch]
        node.end = True

    def search(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                return False
            node = node.children[ch]
        return node.end

    def starts_with(self, prefix):
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return False
            node = node.children[ch]
        return True


class MinHeap:
    def __init__(self, items=None):
        import heapq
        self._data = list(items) if items else []
        heapq.heapify(self._data)

    def push(self, val):
        import heapq
        heapq.heappush(self._data, val)

    def pop(self):
        import heapq
        return heapq.heappop(self._data)

    def peek(self):
        return self._data[0] if self._data else None

    def __len__(self):
        return len(self._data)


class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, x, y):
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        if self.rank[rx] < self.rank[ry]:
            self.parent[rx] = ry
        elif self.rank[rx] > self.rank[ry]:
            self.parent[ry] = rx
        else:
            self.parent[ry] = rx
            self.rank[rx] += 1
        return True

    def is_connected(self, x, y):
        return self.find(x) == self.find(y)


__all__ = [
    "ListNode",
    "TreeNode",
    "print_linked_list",
    "linked_list_to_list",
    "reverse_linked_list",
    "detect_cycle",
    "middle_node",
    "print_tree",
    "has_path_sum",
    "Trie",
    "MinHeap",
    "UnionFind",
]
