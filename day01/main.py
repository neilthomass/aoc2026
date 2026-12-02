from collections import Counter

with open("input.txt") as file:
    ids = [int(line) for line in file]

counts: Counter[int] = Counter(ids)
counts_ordered: list[int] = sorted(counts, key= lambda x: counts[x])

def part1() -> None:
    a, b, c = counts_ordered[:3]
    print(f"Product of top 3: {a * b * c}")

def part2() -> None:
    a, b, c = counts_ordered[-3:]
    print(f"Product of bottom 3: {a * b * c}")

part1()
part2()