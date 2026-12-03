with open("input.txt") as file:
    grid = [line.strip() for line in file]
    trees = {(r, c) for r, row in enumerate(grid) for c, spot in enumerate(row) if spot == "#"}
    
    
n = len(grid)
m = len(grid[0])

def check_sqaure(side_len: int, r: int, c: int) -> bool:
    nr = r + side_len
    nc = c - side_len
    return 0 <= nr < n and grid[nr][c] == "#" and 0 <= nc < m and grid[nr][nc] == "#"

def part1() -> int:
    total_squares = 0

    for r, row in enumerate(grid):
        trees = set()
        for c, spot in enumerate(row):
            if spot == "#":
                for tree in trees:
                    total_squares += check_sqaure(c - tree, r, c)
                trees.add(c)

    return total_squares

def check_rotated(tree: tuple[int, int], r: int, c: int) -> bool:
    rt, ct = tree
    dr, dc = r - rt, c - ct
    
    if dr <= 0 or dc <= 0:
        return False
        
    for row, col in ((rt + dc, ct - dr), (r + dc, c - dr)):
        if not (0 <= row < n and 0 <= col < m and grid[row][col] == "#"):
            return False
    return True

def part2() -> int:
    trees: set[tuple[int, int]] = set()
    total_rotated = 0

    for r, row in enumerate(grid):
        for c, spot in enumerate(row):
            if spot == "#":
                
                for tree in trees:
                    total_rotated += check_rotated(tree, r, c)
                    
                trees.add((r, c))

    return total_rotated


print(f"The answer to part 1 is {part1()}")
print(f"The answer to part 2 is {part1() + part2()}")

#current this solution is O(n^3), you can get it to O(n^2) by preprocessing grid as set of trees

def count_squares(trees: set[tuple[int, int]]) -> tuple[int, int]:
    aligned = 0
    tilted = 0

    for r, c in trees:
        for er, ec in trees:
            dr, dc = er - r, ec - c

            if dr < 0 or dc <= 0:
                continue

            c1 = (r + dc, c - dr)
            c2 = (er + dc, ec - dr)

            if c1 in trees and c2 in trees:
                if dr == 0:
                    aligned += 1
                else:
                    tilted += 1


    return aligned, tilted

aligned, tilted = count_squares(trees)
print(f"Optimized part 1: {aligned}")
print(f"Optimized part 2: {aligned + tilted}")