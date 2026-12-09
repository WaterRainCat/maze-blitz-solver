"""64-Maze Blitz: fastest exact shortest-path solver.

Reads a batch of grid mazes and writes one answer per maze: the fewest
4-directional steps from 'S' to 'E', or -1 when unreachable.

I/O: file mode first -- reads the single file in MAKEFUN_INPUT_DIR
(default /input) and writes <id>.out to MAKEFUN_OUTPUT_DIR (default
/output). Falls back to stdin/stdout when no input directory/file exists,
so the listing's free-sample check (piped stdin/stdout) works too.

Algorithm: bidirectional breadth-first search over a flat grid padded
with walls, so neighbours need no bounds checks. Two frontiers expand
level by level, always the smaller one first; the search stops as soon
as the frontiers touch. This is much faster than one-sided BFS when the
shortest path is short, and when 'S' or 'E' is shut inside a small
walled pocket only that pocket is explored from that side instead of
the whole open area. One int array holds both sides' distances:
positive = steps from 'S' + 1, negative = -(steps from 'E' + 1).
"""

import os
import sys

WALL = 35  # ord('#')


def solve_maze(rows, rows_n, cols):
    """Shortest S->E distance in one maze; rows are bytes of length cols."""
    w = cols + 2
    grid = bytearray(b'#' * ((rows_n + 2) * w))
    start = end = -1
    for r in range(rows_n):
        row = rows[r]
        base = (r + 1) * w + 1
        grid[base:base + cols] = row
        j = row.find(b'S')
        if j >= 0:
            start = base + j
        j = row.find(b'E')
        if j >= 0:
            end = base + j

    dist = [0] * len(grid)
    dist[start] = 1
    dist[end] = -1
    front_f = [start]
    front_b = [end]
    while front_f and front_b:
        if len(front_f) <= len(front_b):
            nxt = []
            ap = nxt.append
            for u in front_f:
                du = dist[u]  # steps from S + 1
                for v in (u - 1, u + 1, u - w, u + w):
                    dv = dist[v]
                    if dv == 0 and grid[v] != WALL:
                        dist[v] = du + 1
                        ap(v)
                    elif dv < 0:
                        return du - dv - 1
            front_f = nxt
        else:
            nxt = []
            ap = nxt.append
            for u in front_b:
                du = dist[u]  # -(steps from E + 1)
                for v in (u - 1, u + 1, u - w, u + w):
                    dv = dist[v]
                    if dv == 0 and grid[v] != WALL:
                        dist[v] = du - 1
                        ap(v)
                    elif dv > 0:
                        return dv - du - 1
            front_b = nxt
    return -1


def solve(data):
    lines = data.split(b'\n')
    t = int(lines[0])
    pos = 1
    out = []
    for _ in range(t):
        r, c = lines[pos].split()
        r = int(r)
        c = int(c)
        pos += 1
        out.append(str(solve_maze(lines[pos:pos + r], r, c)))
        pos += r
    return ('\n'.join(out) + '\n').encode()


def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR')
    if in_dir is None and os.path.isdir('/input'):
        try:
            if os.listdir('/input'):
                in_dir = '/input'
        except OSError:
            pass
    if in_dir is not None:
        names = sorted(os.listdir(in_dir))
        name = names[0]
        with open(os.path.join(in_dir, name), 'rb') as f:
            data = f.read()
        if out_dir is None:
            out_dir = '/output'
        os.makedirs(out_dir, exist_ok=True)
        base = name[:-3] if name.endswith('.in') else name
        out_path = os.path.join(out_dir, base + '.out')
        with open(out_path, 'wb') as f:
            f.write(solve(data))
        # The grader reads outputs as another user: make the file
        # world-readable regardless of the process umask.
        os.chmod(out_path, 0o644)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == '__main__':
    main()
