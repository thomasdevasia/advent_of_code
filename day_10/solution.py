def read_input(filename: str) -> list[tuple[list[str], list[int]]]:
    results = []
    with open(filename, "r") as file:
        for line in file:
            indicator_light = [
                char
                for char in line.strip()
                .split(" ")[0]
                .removeprefix("[")
                .removesuffix("]")
            ]
            buttons = []
            for button_list in line.strip().split(" ")[1:-1]:
                buttons.append(
                    [
                        int(x)
                        for x in button_list.removeprefix("(")
                        .removesuffix(")")
                        .split(",")
                    ]
                )

            # print(indicator_light, buttons)
            results.append((indicator_light, buttons))
    return results


def solve(input_data: list[tuple[list[str], list[int]]]) -> int:
    result = 0

    for indicator_light, buttons in input_data:
        print(indicator_light, buttons)
    return result


# path = "input.txt"
path = "input_test.txt"
input_data = read_input(path)
# print(input_data)

result = solve(input_data)
