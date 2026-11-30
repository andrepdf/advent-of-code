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

print(f"answer: {answer}")
