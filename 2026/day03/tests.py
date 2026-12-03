from main import count_squares, make_points

test_cases = [
  (
    make_points(
      """#...#
.....
.....
.....
#...#""".splitlines(),
    ),
    1,
  ),
  (
    make_points(
      """.#..#
.....
.....
.#..#
.....""".splitlines(),
    ),
    1,
  ),
  (
    make_points(
      """.....
.....
.##..
.##..
.....""".splitlines(),
    ),
    1,
  ),
  (
    make_points(
      """#.###
.##.#
##.##
.#.#.
.##.#""".splitlines(),
    ),
    1,
  ),
  (
    make_points(
      """#..#
.##.
.##.
#..#""".splitlines(),
    ),
    2,
  ),
  (
    make_points(
      """#...#
.....
..#.#
.....
#.#.#""".splitlines(),
    ),
    2,
  ),
  (
    make_points(
      """#...#..
.......
..#...#
.......
#...#..
.......
..#...#""".splitlines(),
    ),
    2,
  ),
  (
    make_points(
      """.##..
.##.#
.....
#.##.
..##.
""".splitlines()
    ),
    2,
  ),
  (
    make_points(
      """#.#.#
.....
#.#.#
.....
#.#.#""".splitlines()
    ),
    5,
  ),
  (
    make_points(
      """#####
#####
#####
#####
#####""".splitlines()
    ),
    30,
  ),
]


test_cases_part2 = [
  (
    make_points(
      """#...#
.....
.....
.....
#...#""".splitlines(),
    ),
    1,
  ),
  (
    make_points(
      """.#...
....#
.....
#....
...#.""".splitlines(),
    ),
    1,
  ),
  (
    make_points(
      """..#..
.....
#...#
.....
..#..""".splitlines(),
    ),
    1,
  ),
  (
    make_points(
      """....#..
.......
#......
.......
......#
.......
..#....""".splitlines(),
    ),
    1,
  ),
  (
    make_points(
      """#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""".splitlines(),
    ),
    6,
  ),
  (
    make_points(
      """..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""".splitlines(),
    ),
    6,
  ),
  (
    make_points(
      """#.###
.##.#
##.##
.#.#.
.##.#""".splitlines(),
    ),
    5,
  ),
  (
    make_points(
      """#######
#######
#######
#######
#######
#######
#######""".splitlines(),
    ),
    196,
  ),
]


def run_tests() -> bool:
  ok = True
  for idx, (test, result) in enumerate(test_cases):
    got = count_squares(sorted(test, key=sum))
    if got != result:
      ok = False
      print(f"FAIL test {idx}: expected {result}, got {got}, points={sorted(test)}")
  for idx, (test, result) in enumerate(test_cases_part2):
    got = count_squares(sorted(test, key=sum), part2=True)
    if got != result:
      ok = False
      print(f"FAIL part2 test {idx}: expected {result}, got {got}, points={sorted(test)}")
  return ok


if __name__ == "__main__":
  run_tests()
