def input_matrix(rows=None, cols=None, dtype=int, sep=None):
    mat = []
    if rows is not None:
        for i in range(rows):
            line = input(f"Row {i+1}: ").strip()
            vals = line.split(sep) if sep else line.split()
            if cols is not None and len(vals) != cols:
                raise ValueError(f"Expected {cols} elements, got {len(vals)}")
            mat.append([dtype(v) for v in vals])
    else:
        print("Enter matrix rows (empty line to stop):")
        while True:
            line = input().strip()
            if not line:
                break
            vals = line.split(sep) if sep else line.split()
            mat.append([dtype(v) for v in vals])
    return mat


def input_list(n=None, dtype=int, sep=None):
    line = input("Enter values: ").strip()
    vals = line.split(sep) if sep else line.split()
    if n is not None and len(vals) != n:
        raise ValueError(f"Expected {n} elements, got {len(vals)}")
    return [dtype(v) for v in vals]


def input_grid():
    print("Enter grid lines (empty line to stop):")
    grid = []
    while True:
        line = input()
        if not line.strip():
            break
        grid.append(line)
    return grid


def input_linked_list(dtype=int, sep=None):
    from libbs.ds import ListNode
    line = input("Enter linked list values: ").strip()
    vals = line.split(sep) if sep else line.split()
    return ListNode.from_list([dtype(v) for v in vals])


def input_tree(dtype=int):
    from libbs.ds import TreeNode
    line = input("Enter tree level-order (null for gaps): ").strip()
    vals = line.split()
    parsed = []
    for v in vals:
        if v.lower() in ("null", "none", "n"):
            parsed.append(None)
        else:
            parsed.append(dtype(v))
    return TreeNode.from_level_order(parsed)


__all__ = [
    "input_matrix",
    "input_list",
    "input_grid",
    "input_linked_list",
    "input_tree",
]
