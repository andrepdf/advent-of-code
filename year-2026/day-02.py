colors = ['r', 'o', 'y', 'g', 'b', 'v']

def distance(cursor: int, waypoint: int) -> int:
    return 6 if cursor == waypoint else (waypoint - cursor) % 6

with open("day-02.txt", "r") as file:
    input = file.read().strip()

# Part 1

answer = 0
cursor = 0

for color in input:
    waypoint = colors.index(color)
    answer += distance(cursor, waypoint)
    cursor = waypoint

print(f"answer (part 1): {answer}")

# Part 2

answer = 0
cursor = 0

counts: dict[str, int] = {}
for color in input:
    counts[color] = counts.get(color, 0) + 1

for _ in range(len(counts)):
    color = max(counts, key = lambda c: distance(cursor, colors.index(c)))
    waypoint = colors.index(color)
    answer += distance(cursor, waypoint) + 6 * (counts.pop(color) - 1)
    cursor = waypoint

print(f"answer (part 2): {answer}")
