import argparse

DEBUG = False


def fits(colors: list[tuple[int, str]], period: int) -> bool:
  slots = {}
  for idx, color in colors:
    position = idx % period
    if slots.get(position, color) != color:
      return False
    slots[position] = color
  return True


def get_price(barcode: str) -> int:
  barcode = barcode.strip()
  min_len = max(len(set(barcode) - {"?"}), 1)
  colors = [(pos, val) for pos, val in enumerate(barcode) if val != "?"]

  for period in range(min_len, len(barcode) + 1):
    if fits(colors, period):
      if DEBUG:
        print(f"The barcode {barcode} got cost {period}")
      return period
  raise ValueError(f"No valid cost found for barcode {barcode!r}")


def check(barcode, expected):
  got = get_price(barcode)
  assert got == expected, f"get_price({barcode!r}) = {got}, expected {expected}"


def test_get_price():
  check("o??v???y", 5)
  check("??bg?v??", 4)
  check("??b?????", 1)
  check("????????", 1)
  check("?rv", 2)
  check("rrr", 1)
  check("rgbrgbrgbr", 3)
  check("gyv?r", 5)


if __name__ == "__main__":
  parser = argparse.ArgumentParser()
  parser.add_argument(
    "--debug", action="store_true", help="print the cost of each barcode"
  )
  DEBUG = parser.parse_args().debug

  with open("input.txt", "r") as f:
    lines = f.read().split()
  print("part1:", sum(get_price(line) for line in lines))
  print("part2:", get_price("".join(lines)))


# 10093 too high
# 7178 low
