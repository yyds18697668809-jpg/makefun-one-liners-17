import os


def solve():
    for name in os.listdir("/input"):
        if not name.endswith(".in"):
            continue
        with open("/input/" + name, "rb") as f:
            data = list(map(int, f.read().split()))
        n = data[0]
        nums = data[2:]
        edges = list(zip(nums[2::3], nums[0::3], nums[1::3]))
        edges.sort()
        parent = list(range(n))
        size = [1] * n
        par = parent
        sz = size
        total = 0
        taken = 0
        for w, u, v in edges:
            if u == v:
                continue
            a = u
            while par[a] != a:
                par[a] = par[par[a]]
                a = par[a]
            b = v
            while par[b] != b:
                par[b] = par[par[b]]
                b = par[b]
            if a != b:
                if sz[a] < sz[b]:
                    a, b = b, a
                par[b] = a
                sz[a] += sz[b]
                total += w
                taken += 1
                if taken == n - 1:
                    break
        ans = total if taken == n - 1 else -1
        os.makedirs("/output", exist_ok=True)
        out = "/output/" + name[:-3] + ".out"
        with open(out, "w") as f:
            f.write(str(ans) + "\n")
        os.chmod(out, 0o644)


if __name__ == "__main__":
    solve()
