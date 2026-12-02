colors = ['r', 'o', 'y', 'g', 'b', 'v']

# Part 1

answer = 0
cursor = 0

with open("day-02.txt", "r") as file:
    for color in file.read().strip():
        waypoint = colors.index(color)
        answer += 6 if cursor == waypoint else (waypoint - cursor) % 6
        cursor = waypoint

print(f"answer (part 1): {answer}")
