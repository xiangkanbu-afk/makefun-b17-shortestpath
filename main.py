import os
import heapq


def main():
    in_dir = os.environ.get("INPUT_DIR", "/input")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    names = os.listdir(in_dir)
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]
    adj = [[] for _ in range(n)]
    p = 3
    for _ in range(m):
        adj[nums[p]].append((nums[p + 1], nums[p + 2]))
        p += 3
    # Group queries by source, then by target (dedupes repeated pairs).
    by_src = {}
    for i in range(q):
        s = nums[p]
        t = nums[p + 1]
        p += 2
        by_src.setdefault(s, {}).setdefault(t, []).append(i)
    ans = [0] * q
    dist = [0] * n
    seen = [0] * n
    mark = 0
    for s, targets in by_src.items():
        # s == t answers are 0 without any search.
        if s in targets:
            for i in targets.pop(s):
                ans[i] = 0
        if not targets:
            continue
        mark += 1
        dist[s] = 0
        seen[s] = mark
        heap = [(0, s)]
        remaining = len(targets)
        push = heapq.heappush
        pop = heapq.heappop
        while heap and remaining:
            d, u = pop(heap)
            if seen[u] != mark or dist[u] != d:
                continue
            if u in targets:
                for i in targets.pop(u):
                    ans[i] = d
                remaining -= 1
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = d + w
                if seen[v] != mark or nd < dist[v]:
                    seen[v] = mark
                    dist[v] = nd
                    push(heap, (nd, v))
        for t, idxs in targets.items():
            for i in idxs:
                ans[i] = -1
    out = "\n".join(str(a) for a in ans)
    if out:
        out += "\n"
    os.makedirs(out_dir, exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write(out)


if __name__ == "__main__":
    main()
