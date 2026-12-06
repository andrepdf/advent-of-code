with open("day-04.txt", "r") as file:
    input: list[str] = file.read().splitlines()

def reprint_barcode(barcode: str) -> int:
    barcode_length: int = len(barcode)

    for pattern_length in range(1, barcode_length + 1):
        pattern: dict[int, str] = {}

        for barcode_index, color in enumerate(barcode):
            if color == '?':
                continue

            pattern_index: int = barcode_index % pattern_length
            if pattern_index in pattern:
                if pattern[pattern_index] != color:
                    break
            else:
                pattern[pattern_index] = color
        else:
            return pattern_length

    return barcode_length

answer: int

# Part 1

answer = 0

for barcode in input:
    answer += reprint_barcode(barcode)

print(f"answer (part 1): {answer}")

# Part 2

answer = reprint_barcode("".join(input))

print(f"answer (part 2): {answer}")
