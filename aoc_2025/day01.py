def part1(data):
    dial = 50
    result = 0
    for direction, dist in data:
        match direction:
            case "L":
                dial += -dist
            case "R":
                dial += +dist
        if dial % 100 == 0:
            result += 1
    return result


def parse_input(lines):
    return [(line[0], int(line[1:])) for line in lines]


if __name__ == "__main__":
    from pathlib import Path
    
    input_path = Path(__file__).parent / "input" / "day01.txt"
    with input_path.open() as input_file:
        input_data = parse_input(input_file.readlines())

    print(part1(input_data))