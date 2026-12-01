from functools import cache


def read_input(filename: str) -> list[list[str]]:
    result = []
    with open(filename, "r") as file:
        temp = []
        for line in file:
            temp = [char for char in line.strip()]
            result.append(temp)
    return result


def find_start(grid: list[list[str]]) -> tuple[int, int]:
    for i, row in enumerate(grid):
        for j, char in enumerate(row):
            if char == "S":
                return (i, j)
    raise ValueError("Start position 'S' not found in the grid.")


def print_grid(grid: list[list[str]]) -> None:
    for line in grid:
        print(line)
    print("-----")


@cache
def move(x: int, y: int) -> int:
    if y >= len(input_grid):
        return 1
    if input_grid[y][x] == "^":
        return move(x - 1, y) + move(x + 1, y)
    return move(x, y + 1)


path = "input.txt"
# path = "input_test.txt"
input_grid = read_input(path)
print_grid(input_grid)

start_pos = find_start(input_grid)
# print(f"Start position: {start_pos}")

result = move(start_pos[1], start_pos[0])
print(f"Final Result: {result}")
