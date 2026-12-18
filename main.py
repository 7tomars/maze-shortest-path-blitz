#!/usr/bin/env python3
"""Maze shortest-path solver.

Input: one file holding several mazes separated by a blank line.
Each maze is a rectangle of '#', '.', 'S', 'E'. Output one integer
per maze: the 4-directional shortest path length from S to E, or -1.

Bidirectional BFS over a flat bytearray grid; each side marks its
visited cells with its own byte, frontiers are lists of flat indices.
"""
import os
import sys
from glob import glob

WALL = 35
START = 83
GOAL = 69


def solve_maze(rows):
    height = len(rows)
    if height == 0:
        return -1
    width = len(rows[0])
    if width == 0:
        return -1
    grid = bytearray(b"".join(rows))
    try:
        start = grid.index(START)
        goal = grid.index(GOAL)
    except ValueError:
        return -1
    if start == goal:
        return 0
    mark_a = 1
    mark_b = 2
    grid[start] = mark_a
    grid[goal] = mark_b
    front_a = [start]
    front_b = [goal]
    dist_a = 0
    dist_b = 0
    w = width
    total = w * height
    while front_a and front_b:
        if len(front_a) <= len(front_b):
            dist_a += 1
            nxt = []
            append = nxt.append
            for cell in front_a:
                col = cell % w
                if col:
                    nb = cell - 1
                    v = grid[nb]
                    if v == mark_b:
                        return dist_a + dist_b
                    if v != WALL and v != mark_a:
                        grid[nb] = mark_a
                        append(nb)
                if col != w - 1:
                    nb = cell + 1
                    v = grid[nb]
                    if v == mark_b:
                        return dist_a + dist_b
                    if v != WALL and v != mark_a:
                        grid[nb] = mark_a
                        append(nb)
                nb = cell - w
                if nb >= 0:
                    v = grid[nb]
                    if v == mark_b:
                        return dist_a + dist_b
                    if v != WALL and v != mark_a:
                        grid[nb] = mark_a
                        append(nb)
                nb = cell + w
                if nb < total:
                    v = grid[nb]
                    if v == mark_b:
                        return dist_a + dist_b
                    if v != WALL and v != mark_a:
                        grid[nb] = mark_a
                        append(nb)
            front_a = nxt
        else:
            dist_b += 1
            nxt = []
            append = nxt.append
            for cell in front_b:
                col = cell % w
                if col:
                    nb = cell - 1
                    v = grid[nb]
                    if v == mark_a:
                        return dist_a + dist_b
                    if v != WALL and v != mark_b:
                        grid[nb] = mark_b
                        append(nb)
                if col != w - 1:
                    nb = cell + 1
                    v = grid[nb]
                    if v == mark_a:
                        return dist_a + dist_b
                    if v != WALL and v != mark_b:
                        grid[nb] = mark_b
                        append(nb)
                nb = cell - w
                if nb >= 0:
                    v = grid[nb]
                    if v == mark_a:
                        return dist_a + dist_b
                    if v != WALL and v != mark_b:
                        grid[nb] = mark_b
                        append(nb)
                nb = cell + w
                if nb < total:
                    v = grid[nb]
                    if v == mark_a:
                        return dist_a + dist_b
                    if v != WALL and v != mark_b:
                        grid[nb] = mark_b
                        append(nb)
            front_b = nxt
    return -1


def solve_bytes(data):
    answers = []
    rows = []
    for line in data.split(b"\n"):
        line = line.rstrip(b"\r")
        if line.strip() == b"":
            if rows:
                answers.append(solve_maze(rows))
                rows = []
        else:
            rows.append(line)
    if rows:
        answers.append(solve_maze(rows))
    return answers


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    inputs = sorted(glob(os.path.join(in_dir, "*.in")))
    if not inputs:
        data = sys.stdin.buffer.read()
        out = "\n".join(str(a) for a in solve_bytes(data))
        sys.stdout.write(out + ("\n" if out else ""))
        return
    os.makedirs(out_dir, exist_ok=True)
    for path in inputs:
        with open(path, "rb") as fh:
            data = fh.read()
        answers = solve_bytes(data)
        name = os.path.basename(path)
        stem = name[:-3] if name.endswith(".in") else name
        with open(os.path.join(out_dir, stem + ".out"), "w") as fh:
            fh.write("\n".join(str(a) for a in answers))
            if answers:
                fh.write("\n")


if __name__ == "__main__":
    main()
