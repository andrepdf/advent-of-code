from collections.abc import Callable

answer: int

with open("day-05.txt", "r") as file:
    input: str = file.read()

tokens: list[str] = [tail.split(']')[0] for tail in input.split('[')[1:]]
length: int = len(tokens)

buttons: list[Callable[[int], int]] = []

for token in tokens:
    if "*" in token:
        k = int(token[1:])
        buttons.append(lambda n, k=k: n * k)
    elif "/" in token:
        k = int(token[1:])
        buttons.append(lambda n, k=k: n // k)
    elif "->" in token:
        lhs, rhs = token.split("->")
        buttons.append(lambda n, lhs=lhs, rhs=rhs: int(str(n).replace(lhs, rhs)))
    elif token == "oct":
        buttons.append(lambda n: int(oct(n)[2:]))
    elif token == "bksp":
        buttons.append(lambda n: n // 10)
    else:
        buttons.append(lambda n, token=token: int(str(n) + token))

# Part 1

results: set[int] = {0}

for b1 in buttons:
    results.add(b1(0))

for b1 in buttons:
    for b2 in buttons:
        results.add(b2(b1(0)))

for b1 in buttons:
    for b2 in buttons:
        for b3 in buttons:
            results.add(b3(b2(b1(0))))

answer = sum(results)

print(f"answer (part 1): {answer}")

# Part 2

limit: int = 9999
numbers: set[int] = {0}
results: set[int] = {0}

while numbers:
    new_numbers: set[int] = set()
    for number in numbers:
        for button in buttons:
            result: int = button(number)
            if 0 <= result <= limit and result not in results:
                results.add(result)
                new_numbers.add(result)
    numbers = new_numbers

answer = sum(results)

print(f"answer (part 2): {answer}")
