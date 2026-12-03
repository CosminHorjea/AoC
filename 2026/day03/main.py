def make_points(grid):
  points: set[tuple[int, int]] = set()
  for r, row in enumerate(grid):
    for c, ch in enumerate(row):
      if ch == "#":
        points.add((r, c))
  return points


def squares_on_side(points: set[tuple[int, int]], p1, p2, part2) -> int:
  (x1, y1), (x2, y2) = p1, p2
  dx, dy = x2 - x1, y2 - y1
  if not part2 and dx != 0 and dy != 0:
    return 0
  found = 0
  for rx, ry in ((-dy, dx), (dy, -dx)):
    if (x1 + rx, y1 + ry) in points and (x2 + rx, y2 + ry) in points:
      found += 1
  return found


def count_squares(points, part2=False):
  pts = list(points)
  lookup = set(pts)
  total = 0
  for i in range(len(pts)):
    for j in range(i + 1, len(pts)):
      total += squares_on_side(lookup, pts[i], pts[j], part2)
  return total // 4  # each square is found once per side


# 76 is wrong

if __name__ == "__main__":
  from tests import run_tests

  if run_tests():
    with open("input.txt", "r") as f:
      points = make_points([x.strip() for x in f])
    print("part1:", count_squares(sorted(points, key=sum)))
    print("part2:", count_squares(sorted(points, key=sum), part2=True))
