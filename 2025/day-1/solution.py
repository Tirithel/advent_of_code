def solve():
    dial_count = 50
    zero_count = 0
    with open("2025/day-1/input.txt", "r") as file:
        for line in file:
            line = line.strip()
            direction, steps = line[0], int(line[1:])

            # increment right
            if direction == "R":
                dial_count = (dial_count + steps) % 100
            #increment left
            elif direction == "L":
                dial_count = abs((dial_count - steps) % 100)

            if dial_count == 0: zero_count += 1

    return zero_count

def solve2():
    dial_count = 50
    zero_count = 0
    with open("2025/day-1/input.txt", "r") as file:
        for line in file:
            line = line.strip()
            direction, steps = line[0], int(line[1:])

            # increment right
            if direction == "R":
                zero_count += (dial_count + steps) // 100 - dial_count // 100
                dial_count = (dial_count + steps) % 100
            #increment left
            elif direction == "L":
                end_pos = abs((dial_count - steps) % 100)
                zero_count += (dial_count - 1) // 100 - (dial_count - steps - 1) // 100
                dial_count = end_pos

    return zero_count

if __name__ == "__main__":
    print(solve())
    print(solve2())
