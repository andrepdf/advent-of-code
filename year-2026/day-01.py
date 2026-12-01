counts: dict[int, int]

# Part 1

counts = {}

with open("day-01.txt", "r") as file:
    for id in map(int, file.read().splitlines()):
        counts[id] = counts.get(id, 0) + 1

top3 = sorted(counts, key=lambda k: counts[k], reverse=True)[:3]
answer = top3[0] * top3[1] * top3[2]

print(f"answer (part 1): {answer}")

# Part 2

counts = {}

with open("day-01.txt", "r") as file:
    for id in map(int, file.read().splitlines()):
        counts[id] = counts.get(id, 0) + 1

top3 = sorted(counts, key=lambda k: counts[k])[:3]
answer = top3[0] * top3[1] * top3[2]

print(f"answer (part 2): {answer}")
