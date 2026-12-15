import os

BITS = [1 << i for i in range(40)]
NOT_BITS = [~(1 << i) for i in range(40)]


def clique_size(comp, p0):
    # Maximum clique in the complement graph restricted to mask p0,
    # which is a maximum independent set of the original graph.
    # Tomita-style branch and bound: greedy colouring of the complement
    # (built by extracting colour classes with bitmask operations)
    # gives an upper bound for every candidate vertex.
    best = 0
    cand = p0
    c = 0
    while cand:
        lsb = cand & -cand
        c += 1
        cand &= comp[lsb.bit_length() - 1]
    best = c
    cand = p0
    c = 0
    while cand:
        c += 1
        cand &= comp[cand.bit_length() - 1]
    if c > best:
        best = c

    def expand(p, depth):
        nonlocal best
        # Colour classes are extracted one at a time; starts[k] is the
        # index in verts where colour class k + 1 begins, so a vertex
        # in class k + 1 can extend the clique by at most k + 1.
        # Vertices are taken from the top bit down: one bit_length
        # call per vertex, and no separate bounds list to append to.
        verts = []
        starts = []
        rem = p
        while rem:
            starts.append(len(verts))
            avail = rem
            while avail:
                v = avail.bit_length() - 1
                bit = BITS[v]
                verts.append(v)
                rem ^= bit
                avail = (avail ^ bit) & ~comp[v]
        starts.append(len(verts))
        for ci in range(len(starts) - 2, -1, -1):
            if depth + ci + 1 <= best:
                return
            for i in range(starts[ci + 1] - 1, starts[ci] - 1, -1):
                v = verts[i]
                new_p = p & comp[v]
                if new_p:
                    expand(new_p, depth + 1)
                elif depth + 1 > best:
                    best = depth + 1
                p ^= BITS[v]

    expand(p0, 0)
    return best


def solve(comp, n):
    # comp[v] = bitmask of vertices not adjacent to v (excluding v).
    full = (1 << n) - 1
    alive = full
    taken = 0  # independent-set vertices fixed by reductions
    # Isolated vertices belong to some maximum independent set, and so
    # does every leaf (its neighbour then leaves the graph).  In the
    # complement, an isolated vertex is joined to every other alive
    # vertex and a leaf to all but one.
    while alive:
        ac = alive.bit_count()
        iso = 0
        leaves = 0
        leaf_neighbours = 0
        m = alive
        while m:
            v = m.bit_length() - 1
            lsb = BITS[v]
            m ^= lsb
            d = (comp[v] & alive).bit_count()
            if d == ac - 1:
                iso |= lsb
            elif d == ac - 2:
                leaves |= lsb
                leaf_neighbours |= alive & ~comp[v] & ~lsb
        if iso:
            taken += iso.bit_count()
            alive &= ~iso
            continue
        if not leaves:
            break
        # A leaf whose neighbour is also a leaf forms a lone edge:
        # exactly one of the two is taken.  Every other leaf is taken
        # together with removing its neighbour; leaves sharing a
        # neighbour are all taken at once.
        paired = 0
        m = leaves
        while m:
            v = m.bit_length() - 1
            lsb = BITS[v]
            m ^= lsb
            if (alive & ~comp[v] & ~lsb) & leaves:
                paired |= lsb
        if paired:
            taken += paired.bit_count() // 2
            alive &= ~paired
            leaves &= ~paired
            if not leaves:
                continue
            leaf_neighbours = 0
            m = leaves
            while m:
                lsb = m & -m
                v = lsb.bit_length() - 1
                m ^= lsb
                leaf_neighbours |= alive & ~comp[v] & ~lsb
        taken += leaves.bit_count()
        alive &= ~(leaves | leaf_neighbours)
    if not alive:
        return n - taken
    # Split into connected components of the original graph; the
    # independent set of a disjoint union is the sum over its parts.
    # This keeps the colouring bound from accumulating a gap per part.
    total = taken
    unseen = alive
    while unseen:
        lsb = unseen & -unseen
        comp_mask = 0
        frontier = lsb
        while frontier:
            comp_mask |= frontier
            nxt = 0
            m = frontier
            while m:
                v = m.bit_length() - 1
                m ^= BITS[v]
                nxt |= alive & ~comp[v]
            frontier = nxt & ~comp_mask
        unseen &= ~comp_mask
        if comp_mask == alive:
            total += clique_size(comp, alive)
            break
        total += clique_size(comp, comp_mask)
    return n - total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    with open(os.path.join(in_dir, name), "rb") as f:
        ints = iter(map(int, f.read().split()))
    answers = []
    for _ in range(next(ints)):
        n = next(ints)
        m = next(ints)
        full = (1 << n) - 1
        # Build the complement masks directly: every edge clears one
        # bit in each endpoint's mask.  Duplicate edges clear it again.
        comp = [full ^ BITS[v] for v in range(n)]
        for _ in range(m):
            u = next(ints)
            v = next(ints)
            comp[u] &= NOT_BITS[v]
            comp[v] &= NOT_BITS[u]
        answers.append(str(solve(comp, n)))
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
        f.write("\n".join(answers) + "\n")


main()
