# SPDX-License-Identifier: MIT
"""Exact minimum spanning tree weight, built for speed.

Reads the single graph in /input/<id>.in and writes the MST total
(or -1 when disconnected) to /output/<id>.out.

Kruskal's algorithm with two constant-factor choices that matter in
CPython: edges are ordered by sorting indices against the weight list
(so comparisons touch plain ints, never tuples), and components are
tracked as a label per vertex merged small-to-large, so testing
whether an edge joins two components is two list lookups instead of
two union-find walks. Weights stay exact Python ints end to end, so
totals past 2**63 print in full. Loops never join two components, so
they fall out of the scan on their own; a graph that runs out of
edges before n - 1 are taken is disconnected and answers -1.
"""

import os


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    if n == 1:
        return 0
    if nums[1] < n - 1:
        return -1
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    order = sorted(range(len(ws)), key=ws.__getitem__)
    comp = list(range(n))
    members = list(map(list, zip(range(n))))
    total = 0
    taken = 0
    need = n - 1
    for i in order:
        cu = comp[us[i]]
        cv = comp[vs[i]]
        if cu != cv:
            mu = members[cu]
            mv = members[cv]
            if len(mu) < len(mv):
                cu, cv = cv, cu
                mu, mv = mv, mu
            for x in mv:
                comp[x] = cu
            mu.extend(mv)
            total += ws[i]
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        answer = solve(f.read())
    out = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, out), "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
