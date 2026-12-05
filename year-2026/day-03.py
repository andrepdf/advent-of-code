with open("day-03.txt", "r") as file:
    lines: list[str] = file.read().splitlines()
    trees: list[list[bool]] = [[char == '#' for char in line] for line in lines]

height: int = len(trees)
width: int = len(trees[0])

# Part 1

answer = 0

for y0 in range(height):
    for x0 in range(width):
        if not trees[y0][x0]:
            continue
        for length in range(1, min(height - y0, width - x0)):
            y1 = y0 + length
            x1 = x0 + length
            if trees[y0][x1] and trees[y1][x0] and trees[y1][x1]:
                answer += 1

print(f"answer (part 1): {answer}")

# Part 2

answer = 0

for y0 in range(height):
    for x0 in range(width):
        if not trees[y0][x0]:
            continue
        for y1 in range(y0, height):
            for x1 in range(x0 + 1, width):
                if not trees[y1][x1]:
                    continue

                dx = x1 - x0
                dy = y1 - y0

                # calculate reflected corners
                x0r = x0 - dy
                y0r = y0 + dx
                x1r = x1 - dy
                y1r = y1 + dx

                # check grid bounds
                if x0r < 0 or x0r >= width or y0r < 0 or y0r >= height:
                    continue
                if x1r < 0 or x1r >= width or y1r < 0 or y1r >= height:
                    continue

                if trees[y0r][x0r] and trees[y1r][x1r]:
                    answer += 1

print(f"answer (part 2): {answer}")
