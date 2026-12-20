import os
import sys
from collections import deque


def solve_maze(rows):
    h = len(rows)
    w = len(rows[0])
    flat = "".join(rows)
    s = flat.index("S")
    e = flat.index("E")
    if s == e:
        return 0
    # Level-by-level BFS: visited marks cells already reached; the frontier
    # holds every cell at the current distance, so the step count at which
    # E first appears in a frontier expansion is the shortest distance.
    visited = bytearray(h * w)
    visited[s] = 1
    frontier = [s]
    dist = 0
    while frontier:
        dist += 1
        nxt = []
        for pos in frontier:
            r, c = divmod(pos, w)
            # up
            if r > 0:
                np_ = pos - w
                if not visited[np_] and flat[np_] != "#":
                    if np_ == e:
                        return dist
                    visited[np_] = 1
                    nxt.append(np_)
            # down
            if r + 1 < h:
                np_ = pos + w
                if not visited[np_] and flat[np_] != "#":
                    if np_ == e:
                        return dist
                    visited[np_] = 1
                    nxt.append(np_)
            # left
            if c > 0:
                np_ = pos - 1
                if not visited[np_] and flat[np_] != "#":
                    if np_ == e:
                        return dist
                    visited[np_] = 1
                    nxt.append(np_)
            # right
            if c + 1 < w:
                np_ = pos + 1
                if not visited[np_] and flat[np_] != "#":
                    if np_ == e:
                        return dist
                    visited[np_] = 1
                    nxt.append(np_)
        frontier = nxt
    return -1


def main():
    inp_dir = "/input"
    out_dir = "/output"
    if os.path.isdir(inp_dir) and os.listdir(inp_dir):
        name = os.listdir(inp_dir)[0]
        with open(os.path.join(inp_dir, name), "r") as f:
            text = f.read()
        answers = []
        block = []
        for line in text.split("\n"):
            if line == "":
                if block:
                    answers.append(str(solve_maze(block)))
                    block = []
            else:
                block.append(line)
        if block:
            answers.append(str(solve_maze(block)))
        os.makedirs(out_dir, exist_ok=True)
        out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
        with open(os.path.join(out_dir, out_name), "w") as f:
            f.write("\n".join(answers) + "\n")
    else:
        # Local manual mode: read stdin, print answers.
        text = sys.stdin.read()
        answers = []
        block = []
        for line in text.split("\n"):
            if line == "":
                if block:
                    answers.append(str(solve_maze(block)))
                    block = []
            else:
                block.append(line)
        if block:
            answers.append(str(solve_maze(block)))
        sys.stdout.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
