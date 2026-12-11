"""Minimum spanning tree solver, pure Python 3.13 stdlib.

Reads one undirected weighted graph from /input/<id>.in and writes the
exact total weight of its minimum spanning tree to /output/<id>.out,
or -1 when the graph is not connected. Standard input and output are
not used: the grader closes stdin and never reads stdout.

Input format: line 1 holds n (vertices) and m (edges); each of the
next m lines holds u, v, w (an undirected edge between 0-based
vertices u and v of weight w, 0 <= w < 2**62). A graph of one vertex
is connected and its answer is 0. Loops and repeated edges may occur,
and equal weights are common.

Method: Kruskal. Edges are scanned in ascending weight order with an
iterative union-find (path halving + union by size). The order comes
from the built-in sort, except when every weight is small (max weight
<= 4096), where a counting sort over the weights is faster than
sorting. All weights are exact Python integers, so answers past 2**63
stay exact.
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"
SMALL_WEIGHT = 4096


def solve(data):
    """Return the MST total weight, or -1 if the graph is disconnected."""
    nums = list(map(int, data.split()))
    if len(nums) < 2:
        return -1
    n = nums[0]
    m = nums[1]
    if n <= 1:
        return 0
    if m < n - 1:
        return -1
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    wmax = max(ws)
    if wmax <= SMALL_WEIGHT:
        buckets = [[] for _ in range(wmax + 1)]
        for i, w in enumerate(ws):
            buckets[w].append(i)
        for w in range(len(buckets)):
            for i in buckets[w]:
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
                    total += w
                    taken += 1
                    if taken == need:
                        return total
        return -1
    edges = list(zip(ws, us, vs))
    edges.sort()
    for w, u, v in edges:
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
            total += w
            taken += 1
            if taken == need:
                break
    if taken != need:
        return -1
    return total


def main():
    names = os.listdir(INPUT_DIR)
    name = names[0]
    in_path = os.path.join(INPUT_DIR, name)
    out_path = os.path.join(OUTPUT_DIR, name[:-3] + ".out")
    with open(in_path, "rb") as f:
        data = f.read()
    answer = solve(data)
    with open(out_path, "w") as f:
        f.write(str(answer))
        f.write("\n")


main()
