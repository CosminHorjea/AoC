import itertools

pattern = "roygbv"


def get_step_distance(pattern, start_letter, end_letter):
    index_start_letter = pattern.find(start_letter)
    index_end_letter = pattern.find(end_letter)

    if index_start_letter < 0 or index_end_letter < 0:
        raise ValueError(
            f"Character not in pattern: {start_letter!r} or {end_letter!r}"
        )

    if start_letter == end_letter:
        return len(pattern)

    if index_end_letter < index_start_letter:
        return index_end_letter - index_start_letter + len(pattern)

    return index_end_letter - index_start_letter


def test_step_distance():
    assert get_step_distance(pattern, "r", "o") == 1
    assert get_step_distance(pattern, "v", "b") == 5
    assert get_step_distance(pattern, "o", "b") == 3
    assert get_step_distance(pattern, "b", "b") == 6


def get_distance(pattern: str, program: str):
    return sum(
        get_step_distance(pattern, x, y)
        for x, y in itertools.pairwise(pattern[0] + program)
    )


ORDER = "r" + pattern[:0:-1]  # "rvbgyo"


def sort_key(x):
    return ORDER.find(x)


if __name__ == "__main__":
    test_step_distance()

    with open("input.txt") as f:
        program: str = f.readline().strip()

    print("part1:", get_distance(pattern, program))

    sorted_program = "".join(sorted(program, key=sort_key))
    print(sorted_program)
    print("part2:", get_distance(pattern, sorted_program))


# 6083 - low
# 6096 - wrong
