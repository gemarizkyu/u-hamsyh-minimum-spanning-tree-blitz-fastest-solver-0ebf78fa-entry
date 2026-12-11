# Minimum Spanning Tree solver — Kruskal with union-find.
#
# Reads the graph from /input/<id>.in (the only file in /input) and writes
# the total weight of a minimum spanning tree, or -1 when the graph is not
# connected, to /output/<id>.out. Standard input is closed and standard
# output is not read, so this program uses only the files.
#
# Input format: first line "n m"; then m lines "u v w" (0-based vertices,
# 0 <= w < 2**62). Loops and repeated edges may occur. n >= 1; a single
# vertex is connected and its answer is 0. The answer may exceed 2**63,
# so it is kept as an exact Python integer.
import os


def kruskal(n, us, vs, ws, order):
    """Total MST weight, or -1 when the graph is not connected.

    Union-find with path halving and union by size; find is inlined in the
    edge loop so the hot path stays tight. Loops are skipped naturally
    (both ends share a root) and repeated edges are handled by weight
    order, so no edge is ever dropped before sorting. Edges are visited
    in weight order through `order`, an index permutation sorted by
    weight, which avoids building a tuple per edge.
    """
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for i in order:
        u = us[i]
        v = vs[i]
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        ru = u
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        rv = v
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += ws[i]
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def solve() -> None:
    # The grader mounts the case's input at /input and reads the answer
    # from /output in its container; under the process driver those are
    # per-case directories named by MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    names = os.listdir(in_dir)
    in_path = os.path.join(in_dir, names[0])
    with open(in_path, "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    if n == 1:
        answer = 0
    else:
        # Parallel arrays; the weight-sorted index permutation is built
        # with a key lookup, which sorts plain ints and skips tuple
        # construction entirely.
        us = nums[2::3]
        vs = nums[3::3]
        ws = nums[4::3]
        order = sorted(range(len(ws)), key=ws.__getitem__)
        answer = kruskal(n, us, vs, ws, order)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    stem = os.path.splitext(names[0])[0]
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write(str(answer))
        f.write("\n")


if __name__ == "__main__":
    solve()
