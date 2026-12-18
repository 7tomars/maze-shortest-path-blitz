import os

# Translate table: wall/newline -> 0, open -> 1, S -> 2, E -> 3.
# Written as runs of one byte so the compiler folds it to a constant
# instead of building it cell by cell at start-up.
_TABLE = (
    b"\x01" * 10 + b"\x00" + b"\x01" * 24 + b"\x00" + b"\x01" * 33
    + b"\x03" + b"\x01" * 13 + b"\x02" + b"\x01" * 172
)


def solve(chunk):
    s = chunk.find(b"S")
    e = chunk.find(b"E")
    nl = chunk.find(b"\n")
    stride = (nl if nl >= 0 else len(chunk)) + 1
    sr, sc = divmod(s, stride)
    er, ec = divmod(e, stride)
    man = abs(sr - er) + abs(sc - ec)
    if man == 1:
        return 1
    if 35 not in chunk:
        return man
    # Estimate the wall share from a strided sample of about 4,096
    # cells instead of counting every wall: the share only picks the
    # grid representation below, and a full count is a whole extra
    # pass over the maze. An odd step keeps the sample from lining
    # up with alternating wall/open rows or a pillar lattice.
    step = len(chunk) // 4096 or 1
    if step > 1 and not step % 2:
        step += 1
    sampled = chunk[::step]
    walls = sampled.count(35)
    # Flat grid padded with a wall row above and below. The newline at
    # the end of every row translates to a wall, so left/right moves
    # never wrap into the neighbouring row and the padding rows stop
    # moves off the top and bottom edges. A list of small ints indexes
    # faster than a bytearray when the search visits much of the grid,
    # which corridor and perfect mazes (about half walls) do; only
    # when walls clearly dominate, where one side is usually shut in
    # and the search ends after a few cells, does the bytearray win
    # by avoiding the conversion cost.
    raw = b"\0" * stride + chunk.translate(_TABLE) + b"\0" * stride
    g = list(raw) if walls * 20 <= len(sampled) * 11 else bytearray(raw)
    # Bidirectional BFS, one whole level at a time, always expanding
    # the smaller frontier. Visited cells are marked in place: 2 from
    # S, 3 from E. The first time an expansion steps onto a cell the
    # other side has visited, the two search balls touch; because the
    # balls were disjoint before this level and their radii sum grows
    # by one per level, that sum is exactly the shortest-path length.
    # A frontier of one cell (a corridor) is walked step by step
    # without building a new frontier list per level.
    fa = [s + stride]
    fb = [e + stride]
    da = 0
    db = 0
    while True:
        if len(fa) <= len(fb):
            while len(fa) == 1:
                u = fa[0]
                da += 1
                n = 0
                a = b = c = 0
                v = u - 1
                x = g[v]
                if x == 1:
                    a = v
                    n = 1
                elif x == 3:
                    return da + db
                v = u + 1
                x = g[v]
                if x == 1:
                    if n:
                        b = v
                        n = 2
                    else:
                        a = v
                        n = 1
                elif x == 3:
                    return da + db
                v = u - stride
                x = g[v]
                if x == 1:
                    if n == 2:
                        c = v
                        n = 3
                    elif n:
                        b = v
                        n = 2
                    else:
                        a = v
                        n = 1
                elif x == 3:
                    return da + db
                v = u + stride
                x = g[v]
                if x == 1:
                    if n == 3:
                        g[a] = 2
                        g[b] = 2
                        g[c] = 2
                        g[v] = 2
                        fa = [a, b, c, v]
                        break
                    elif n == 2:
                        c = v
                        n = 3
                    elif n:
                        b = v
                        n = 2
                    else:
                        a = v
                        n = 1
                elif x == 3:
                    return da + db
                if n == 0:
                    return -1
                if n == 1:
                    g[a] = 2
                    fa[0] = a
                    continue
                g[a] = 2
                g[b] = 2
                if n == 3:
                    g[c] = 2
                    fa = [a, b, c]
                else:
                    fa = [a, b]
                break
            if len(fa) > len(fb):
                continue
            da += 1
            new = []
            append = new.append
            for u in fa:
                v = u - 1
                x = g[v]
                if x == 1:
                    g[v] = 2
                    append(v)
                elif x == 3:
                    return da + db
                v = u + 1
                x = g[v]
                if x == 1:
                    g[v] = 2
                    append(v)
                elif x == 3:
                    return da + db
                v = u - stride
                x = g[v]
                if x == 1:
                    g[v] = 2
                    append(v)
                elif x == 3:
                    return da + db
                v = u + stride
                x = g[v]
                if x == 1:
                    g[v] = 2
                    append(v)
                elif x == 3:
                    return da + db
            if not new:
                return -1
            fa = new
        else:
            while len(fb) == 1:
                u = fb[0]
                db += 1
                n = 0
                a = b = c = 0
                v = u - 1
                x = g[v]
                if x == 1:
                    a = v
                    n = 1
                elif x == 2:
                    return da + db
                v = u + 1
                x = g[v]
                if x == 1:
                    if n:
                        b = v
                        n = 2
                    else:
                        a = v
                        n = 1
                elif x == 2:
                    return da + db
                v = u - stride
                x = g[v]
                if x == 1:
                    if n == 2:
                        c = v
                        n = 3
                    elif n:
                        b = v
                        n = 2
                    else:
                        a = v
                        n = 1
                elif x == 2:
                    return da + db
                v = u + stride
                x = g[v]
                if x == 1:
                    if n == 3:
                        g[a] = 3
                        g[b] = 3
                        g[c] = 3
                        g[v] = 3
                        fb = [a, b, c, v]
                        break
                    elif n == 2:
                        c = v
                        n = 3
                    elif n:
                        b = v
                        n = 2
                    else:
                        a = v
                        n = 1
                elif x == 2:
                    return da + db
                if n == 0:
                    return -1
                if n == 1:
                    g[a] = 3
                    fb[0] = a
                    continue
                g[a] = 3
                g[b] = 3
                if n == 3:
                    g[c] = 3
                    fb = [a, b, c]
                else:
                    fb = [a, b]
                break
            if len(fa) <= len(fb):
                continue
            db += 1
            new = []
            append = new.append
            for u in fb:
                v = u - 1
                x = g[v]
                if x == 1:
                    g[v] = 3
                    append(v)
                elif x == 2:
                    return da + db
                v = u + 1
                x = g[v]
                if x == 1:
                    g[v] = 3
                    append(v)
                elif x == 2:
                    return da + db
                v = u - stride
                x = g[v]
                if x == 1:
                    g[v] = 3
                    append(v)
                elif x == 2:
                    return da + db
                v = u + stride
                x = g[v]
                if x == 1:
                    g[v] = 3
                    append(v)
                elif x == 2:
                    return da + db
            if not new:
                return -1
            fb = new


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(in_dir)[0]
    with open(in_dir + "/" + name, "rb") as f:
        data = f.read()
    out = "\n".join(str(solve(chunk)) for chunk in data.split(b"\n\n"))
    with open(out_dir + "/" + name[:-3] + ".out", "w") as f:
        f.write(out + "\n")


main()
