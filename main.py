import os
import sys

BIT = [1 << i for i in range(40)]


def alpha_bbmc(adj, n):
    """Maximum independent set size via max-clique branch and bound
    (Tomita BBMC coloring) on the complement graph. adj: bitmask list."""
    full = (1 << n) - 1
    cadj = [full & ~adj[i] & ~BIT[i] for i in range(n)]
    # lower bound: dynamic min-degree greedy independent set
    best = 0
    mask = full
    while mask:
        bv = -1
        bd = 99
        m = mask
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            m ^= lsb
            d = (adj[v] & mask).bit_count()
            if d < bd:
                bd = d
                bv = v
        best += 1
        mask &= ~(adj[bv] | BIT[bv])
    BL = int.bit_length

    def expand(P, depth):
        nonlocal best
        # greedy coloring of P in complement graph -> color classes;
        # class index is an upper bound on any clique using that class
        classes = []
        append = classes.append
        p = P
        while p:
            q = p
            cls = 0
            while q:
                lsb = q & -q
                cls |= lsb
                p &= ~lsb
                q &= ~(cadj[BL(lsb) - 1] | lsb)
            append(cls)
        for k in range(len(classes), 0, -1):
            if depth + k <= best:
                return
            cls = classes[k - 1]
            while cls:
                lsb = cls & -cls
                v = BL(lsb) - 1
                cls ^= lsb
                newP = P & cadj[v]
                if newP:
                    expand(newP, depth + 1)
                elif depth + 1 > best:
                    best = depth + 1
                P &= ~lsb
                if depth + k <= best:
                    return

    expand(full, 0)
    return best


def tree_cover(adj, verts, root):
    """Min vertex cover of a tree component via DP."""
    parent = {root: -1}
    order = [root]
    for v in order:
        nb = adj[v]
        while nb:
            lsb = nb & -nb
            u = lsb.bit_length() - 1
            nb ^= lsb
            if u not in parent:
                parent[u] = v
                order.append(u)
    # dp0[v]: v not in cover (children must be), dp1[v]: v in cover
    dp0 = {}
    dp1 = {}
    for v in reversed(order):
        s0 = 0
        s1 = 1
        nb = adj[v]
        while nb:
            lsb = nb & -nb
            u = lsb.bit_length() - 1
            nb ^= lsb
            if parent[u] == v:
                s0 += dp1[u]
                s1 += dp0[u] if dp0[u] < dp1[u] else dp1[u]
        dp0[v] = s0
        dp1[v] = s1
    return dp0[root] if dp0[root] < dp1[root] else dp1[root]


def solve_graph(adj, n):
    """Minimum vertex cover size of graph with bitmask adjacency."""
    remaining = (1 << n) - 1
    total = 0
    pos = [0] * n
    while remaining:
        # extract one connected component (bitmask BFS)
        seed = remaining & -remaining
        comp = seed
        frontier = seed
        while frontier:
            nxt = 0
            f = frontier
            while f:
                lsb = f & -f
                v = lsb.bit_length() - 1
                f ^= lsb
                nxt |= adj[v]
            frontier = nxt & remaining & ~comp
            comp |= frontier
        remaining &= ~comp
        verts = []
        m = comp
        deg_sum = 0
        deg_min = 99
        deg_max = 0
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            m ^= lsb
            verts.append(v)
            d = (adj[v] & comp).bit_count()
            deg_sum += d
            if d < deg_min:
                deg_min = d
            if d > deg_max:
                deg_max = d
        s = len(verts)
        if s == 1 or deg_sum == 0:
            continue
        if deg_sum == s * (s - 1):
            total += s - 1  # clique
            continue
        if deg_sum == 2 * (s - 1):
            total += tree_cover(adj, verts, verts[0])
            continue
        if deg_sum == 2 * s and deg_max == 2:
            total += (s + 1) // 2  # simple cycle
            continue
        if s == n and (deg_sum > 13 * s or deg_min == deg_max):
            # single dense or regular component: solve in place;
            # relabeling would not change the vertex order usefully
            total += s - alpha_bbmc(adj, n)
            continue
        # relabel component to 0..s-1; ascending degree when sparse
        if deg_sum <= 13 * s:
            verts.sort(key=lambda v: (adj[v] & comp).bit_count())
        for i, v in enumerate(verts):
            pos[v] = i
        sub = [0] * s
        for i, v in enumerate(verts):
            nb = adj[v] & comp
            mask = 0
            while nb:
                lsb = nb & -nb
                u = lsb.bit_length() - 1
                nb ^= lsb
                mask |= BIT[pos[u]]
            sub[i] = mask
        total += s - alpha_bbmc(sub, s)
    return total


def solve_bytes(data):
    ints = list(map(int, data.split()))
    if not ints:
        return b""
    t = ints[0]
    idx = 1
    out = []
    bit = BIT
    for _ in range(t):
        if idx + 1 >= len(ints):
            break
        n = ints[idx]
        m = ints[idx + 1]
        idx += 2
        adj = [0] * n
        seg = ints[idx:idx + 2 * m]
        idx += 2 * m
        for u, v in zip(seg[0::2], seg[1::2]):
            adj[u] |= bit[v]
            adj[v] |= bit[u]
        out.append(str(solve_graph(adj, n)))
    return ("\n".join(out) + "\n").encode() if out else b""


def main():
    try:
        names = [f for f in os.listdir("/input") if f.endswith(".in")]
    except OSError:
        names = []
    if names:
        os.makedirs("/output", exist_ok=True)
        for name in sorted(names):
            with open("/input/" + name, "rb") as fh:
                data = fh.read()
            result = solve_bytes(data)
            with open("/output/" + name[:-3] + ".out", "wb") as fh:
                fh.write(result)
    else:
        data = sys.stdin.buffer.read()
        if data:
            sys.stdout.buffer.write(solve_bytes(data))


if __name__ == "__main__":
    main()
