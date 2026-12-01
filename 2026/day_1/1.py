def read_input(file_path: str) -> list[str]:
    with open(file_path, "r") as f:
        return [line.strip() for line in f]


def solve(input_data: list[str]) -> None:
    # dict to store values
    values: dict[str, int] = {}
    for item in input_data:
        val = item.strip()
        if val not in values:
            values[val] = 0
        values[val] += 1
    print(values)
    # find top 3
    top_3 = sorted(values.items(), key=lambda x: x[1], reverse=True)[:3]
    print(top_3)
    prod: int = 1
    for val, _ in top_3:
        prod *= int(val)
    print(prod)


if __name__ == "__main__":
    input_data = read_input("./2026/day_1/input1.txt")
    print(input_data)
    solve(input_data)
