# Part 1

answer = 0
dial = 50

with open("day-01.txt", "r") as file:
    for line in file.read().splitlines():
        match (line[0], int(line[1:])):
            case ('L', distance):
                dial = (dial - distance) % 100
            case ('R', distance):
                dial = (dial + distance) % 100
            case _:
                print(f"invalid rotation: {line}")
                break
        if dial == 0:
            answer += 1

print(f"answer (part 1): {answer}")

# Part 2

answer = 0
dial = 50

with open("day-01.txt", "r") as file:
    for line in file.read().splitlines():
        match (line[0], int(line[1:])):
            case ('L', distance):
                distance_to_zero = dial if dial > 0 else 100
                if distance >= distance_to_zero:
                    answer += 1 + (distance - distance_to_zero) // 100
                dial = (dial - distance) % 100
            case ('R', distance):
                answer += (dial + distance) // 100
                dial = (dial + distance) % 100
            case _:
                print(f"invalid rotation: {line}")
                break

print(f"answer (part 2): {answer}")
