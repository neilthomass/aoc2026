with open("input.txt") as file:
    lines = [line.strip() for line in file]

def price_of_barcodes(lines: list[str]) -> int:
    total_cost = 0

    for line in lines:
        for length in range(1, len(line) + 1):
            pattern = ["?"] * length
            valid = True

            for index, char in enumerate(line):
                if char == "?":
                    continue

                i = index % length

                if pattern[i] != "?" and pattern[i] != char:
                    valid = False
                    break

                pattern[i] = char

            if valid:
                total_cost += length
                break
    return total_cost

            
print("Solution to part 1:", price_of_barcodes(lines))
print("Solution to part 2:", price_of_barcodes(["".join(lines)]))