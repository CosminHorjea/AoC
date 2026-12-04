def get_price(barcode: str):
  barcode = barcode.strip()
  unique_colors = set(barcode)
  unique_colors.discard("?")
  min_len = len(unique_colors)
  colors = [(pos, val) for pos, val in enumerate(barcode) if val != "?"]

  if len(colors) == 0:
    print(f"The barcode {barcode} got cost 1")
    return 1

  for i in range(min_len, len(barcode) + 1):
    slots = {}
    ok = True
    for idx, color in colors:
      position = idx % i
      if slots.get(position, color) != color:
        ok = False
        break
      slots[position] = color
    if ok:
      print(f"The barcode {barcode} got cost {i}")
      return i
  raise ValueError(f"No valid cost found for barcode {barcode!r}")


def check(barcode, expected):
  got = get_price(barcode)
  assert got == expected, f"get_price({barcode!r}) = {got}, expected {expected}"


check("o??v???y", 5)
check("??bg?v??", 4)
check("??b?????", 1)
check("????????", 1)
check("?rv", 2)
check("rrr", 1)
check("rgbrgbrgbr", 3)
check("gyv?r", 5)


if __name__ == "__main__":
  with open("input.txt", "r") as f:
    lines = f.readlines()
  print("part1:", sum(map(get_price, lines)))
  print("part2:", get_price("".join([line.strip() for line in lines])))


# 10093 too high
# 7178 low
