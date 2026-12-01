from collections import Counter

with open("input.txt") as file:
    ids = [int(line) for line in file]

counts: Counter[int] = Counter(ids)

a, b, c = sorted(counts, key= lambda x: counts[x])[-3:]
print(f"Product of top 3: {a * b * c}")

a, b, c = sorted(counts, key= lambda x: counts[x])[:3]
print(f"Product of bottom 3: {a * b * c}")