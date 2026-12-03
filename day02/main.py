from collections import defaultdict, Counter

with open("input.txt") as file:
    instructions: str = file.read().strip()
waypoints = "roygbv"

n = len(waypoints)
positions = {char: i for i, char in enumerate(waypoints)}

def distance(a, b):
    return (positions[b] - positions[a]) % n or n

def part1() -> None:
    current = "r"
    total = 0
    
    for char in instructions:
        total += distance(current, char)
        current = char
        
    print(total)

def part2() -> None:
    current = "r"
    total = 0
    counts = Counter(instructions)
    
    while counts:
        total += n * counts.pop(current, 0)
        
        if not counts:
            break
            
        current, dist = max(((char, distance(current, char)) for char in counts), key = lambda x: x[1])
        
        total += dist
        counts[current] -= 1
        
        if counts[current] == 0:
            del counts[current]

    print(total)

part1()
part2()
                
        
        
    
    

