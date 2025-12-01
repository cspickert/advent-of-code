from aoc_2025.day01 import parse_input, part1


def test_part1():
    input_lines = """\
L68
L30
R48
L5
R60
L55
L1
L99
R14
L82""".splitlines()
    data = parse_input(input_lines)
    assert part1(data) == 3