# Problem-solving practice 2 (competition / LeetCode style) - a step up in difficulty.
#
# Most of these are natural fits for a STACK or a QUEUE (this week's data structures).
#
# For EACH problem, work out your problem-solving OUTLINE first - restate the problem,
# try a small example by hand, and sketch your approach - BEFORE you write or generate
# any code. You may use an AI assistant to help implement your plan (see the README),
# but do the thinking first.
#
# Do not rename the functions - the tests use these names.


def eval_rpn(tokens):
    stack = []
    operators = {"+", "-", "*", "/"}

    for token in tokens:
        if token not in operators:
            stack.append(int(token))
            continue

        right = stack.pop()
        left = stack.pop()
        if token == "+":
            result = left + right
        elif token == "-":
            result = left - right
        elif token == "*":
            result = left * right
        else:
            quotient = abs(left) // abs(right)
            result = -quotient if (left < 0) != (right < 0) else quotient
        stack.append(result)

    return stack[-1]


def decode_string(s):
    stack = []
    current = ""
    repeat_count = 0

    for char in s:
        if char.isdigit():
            repeat_count = repeat_count * 10 + int(char)
        elif char == "[":
            stack.append((current, repeat_count))
            current = ""
            repeat_count = 0
        elif char == "]":
            previous, count = stack.pop()
            current = previous + current * count
        else:
            current += char

    return current


def daily_temperatures(temps):
    waits = [0] * len(temps)
    waiting_days = []

    for day, temperature in enumerate(temps):
        while waiting_days and temps[waiting_days[-1]] < temperature:
            previous_day = waiting_days.pop()
            waits[previous_day] = day - previous_day
        waiting_days.append(day)

    return waits


def num_islands(grid):   # Part 4 - stretch (optional)
    if not grid:
        return 0

    rows = len(grid)
    columns = len(grid[0])
    visited = set()
    island_count = 0

    for row in range(rows):
        for column in range(columns):
            if grid[row][column] != "1" or (row, column) in visited:
                continue

            island_count += 1
            visited.add((row, column))
            stack = [(row, column)]

            while stack:
                current_row, current_column = stack.pop()
                for next_row, next_column in (
                    (current_row - 1, current_column),
                    (current_row + 1, current_column),
                    (current_row, current_column - 1),
                    (current_row, current_column + 1),
                ):
                    if (
                        0 <= next_row < rows
                        and 0 <= next_column < columns
                        and grid[next_row][next_column] == "1"
                        and (next_row, next_column) not in visited
                    ):
                        visited.add((next_row, next_column))
                        stack.append((next_row, next_column))

    return island_count


def main():
    # Optional scratch space - try your functions here, then run: python lab10.py
    # print(eval_rpn(["2", "1", "+", "3", "*"]))   # 9
    pass


if __name__ == "__main__":
    main()
