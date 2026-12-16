# 32 Road Networks: Fastest Python Shortest Paths
#
# Design notes (original, tuned against local benchmarks):
# - Every map is one multi-source Dijkstra from all its hubs at once;
#   running one search per hub repeats the same relaxations up to ten
#   times.  The answer per map is the reachable count and the sum of
#   distances, accumulated when a node is settled (popped with its
#   final distance), never when first reached.
# - Input is read whole and split once: map(int, data.split()) parses
#   in C and beats line-by-line reading by a wide margin at 80k roads.
# - Roads live in a list of per-node (target, length) tuple lists.
#   Locally this beat flat counting-sorted arrays (the two Python
#   passes over every road cost more than tuple unpacking saves),
#   parallel target/length lists, and single-int packed edges.
# - Heap entries are packed into one int, distance * 8192 + node
#   (N <= 5000 < 8192): pushes and comparisons move a single small
#   int instead of a tuple, and divmod unpacks on pop.  Locally the
#   packed heap beat tuple entries on the dense, chain and
#   zero-length shapes.  Distances can pass 2^32 and sums 10^13, so
#   everything stays in Python ints.
# - _heapq is imported directly: heapq's Python layer would be
#   recompiled on every run in the read-only sandbox, while the C
#   accelerator is what actually runs.
# - A road is relaxed only when it improves the stored distance, and
#   stale heap entries are skipped by comparing against dist[]; zero
#   length and parallel roads need no special casing under that rule.
import os
from _heapq import heappush, heappop

INF = 1 << 62


def solve_map(nums, i):
    """Solve one map starting at nums[i]; return (line, next_index)."""
    n, m, s = nums[i], nums[i + 1], nums[i + 2]
    i += 3
    hubs = nums[i:i + s]
    i += s
    adj = [[] for _ in range(n)]
    for _ in range(m):
        adj[nums[i]].append((nums[i + 1], nums[i + 2]))
        i += 3
    dist = [INF] * n
    heap = []
    push = heappush
    for h in hubs:
        if dist[h]:
            dist[h] = 0
            push(heap, h)
    pop = heappop
    count = 0
    total = 0
    while heap:
        d, u = divmod(pop(heap), 8192)
        if d != dist[u]:
            continue
        count += 1
        total += d
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                push(heap, nd * 8192 + v)
    return f"{count} {total}", i


def main():
    names = os.listdir("/input")
    if not names:
        return
    name = names[0]
    with open(os.path.join("/input", name), "rb") as fh:
        nums = list(map(int, fh.read().split()))
    lines = []
    i = 1
    for _ in range(nums[0]):
        line, i = solve_map(nums, i)
        lines.append(line)
    stem = name[:-3] if name.endswith(".in") else name
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", stem + ".out"), "w") as fh:
        fh.write("\n".join(lines))
        fh.write("\n")


if __name__ == "__main__":
    main()
