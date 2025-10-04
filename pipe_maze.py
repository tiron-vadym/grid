from collections import deque


DIRS = {
    '|': [(-1, 0), (1, 0)],
    '-': [(0, -1), (0, 1)],
    'L': [(-1, 0), (0, 1)],
    'J': [(-1, 0), (0, -1)],
    '7': [(1, 0), (0, -1)],
    'F': [(1, 0), (0, 1)],
}


def parse(data):
    grid = [list(row) for row in data.splitlines()]
    start = None
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == 'S':
                start = (r, c)
    return grid, start


def neighbors(grid, r, c):
    h, w = len(grid), len(grid[0])
    for dr, dc in DIRS.get(grid[r][c], []):
        nr, nc = r + dr, c + dc
        if 0 <= nr < h and 0 <= nc < w:
            for dr2, dc2 in DIRS.get(grid[nr][nc], []):
                if nr + dr2 == r and nc + dc2 == c:
                    yield nr, nc


def bfs(grid, start):
    q = deque([(start, 0)])
    seen = {start}
    while q:
        (r, c), d = q.popleft()
        for nb in neighbors(grid, r, c):
            if nb not in seen:
                seen.add(nb)
                q.append((nb, d + 1))
    return seen


def part1(grid, start):
    for sym in DIRS:
        grid[start[0]][start[1]] = sym
        if len(list(neighbors(grid, *start))) == 2:
            break
    loop = bfs(grid, start)
    return len(loop) // 2, loop


def part2(grid, loop):
    h, w = len(grid), len(grid[0])
    h2, w2 = h * 2, w * 2
    big = [['.' for _ in range(w2)] for _ in range(h2)]

    for r, c in loop:
        br, bc = r * 2 + 1, c * 2 + 1
        big[br][bc] = '#'
        for dr, dc in DIRS[grid[r][c]]:
            big[br + dr][bc + dc] = '#'

    q = deque([(0, 0)])
    seen = {(0, 0)}

    while q:
        r, c = q.popleft()
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < h2 and 0 <= nc < w2 and (nr, nc) not in seen and big[nr][nc] == '.':
                seen.add((nr, nc))
                q.append((nr, nc))

    inside = 0
    for r in range(h):
        for c in range(w):
            if (r * 2 + 1, c * 2 + 1) not in seen and (r, c) not in loop:
                inside += 1
    return inside


if __name__ == '__main__':
    with open('grid.txt') as f:
        grid_data = f.read()
    grid_maze, start_pos = parse(grid_data)
    p1, loop_cells = part1(grid_maze, start_pos)
    print(f'Part 1: {p1}') # 6942
    print(f'Part 2: {part2(grid_maze, loop_cells)}') # 297
