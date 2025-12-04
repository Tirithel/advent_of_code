def is_invalid_number(num):
    num_str = str(num)
    if len(num_str) % 2 != 0:
        return False
    mid = len(num_str) // 2
    return num_str[:mid] == num_str[mid:]


def is_invalid_number_repeated(num):
    num_str = str(num)
    for segment_len in range(1, len(num_str) // 2 + 1):
        if len(num_str) % segment_len != 0:
            continue
        segment = num_str[:segment_len]
        num_segments = len(num_str) // segment_len
        if num_str == segment * num_segments:
            return True
    return False


def solve1():
    invalid_sum = 0
    with open("2025/day-2/input.txt", "r") as file:
        for line in file:
            for range_str in line.split(","):
                start, end = map(int, range_str.split("-"))
                invalid_sum += sum(i for i in range(start, end + 1) if is_invalid_number(i))
    
    return invalid_sum

def solve2():
    invalid_sum = 0
    with open("2025/day-2/input.txt", "r") as file:
        for line in file:
            for range_str in line.split(","):
                start, end = map(int, range_str.split("-"))
                invalid_sum += sum(i for i in range(start, end + 1) if is_invalid_number_repeated(i))
    
    return invalid_sum

if __name__ == "__main__":
    print(solve1())
    print(solve2())