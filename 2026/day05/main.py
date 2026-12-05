import re
import sys


def apply_button(state: int, button: str, part2=False):
  if button == "[bksp]":
    new_state = state // 10
  elif button == "[oct]":
    new_state = int(oct(state)[2:])
  elif m := re.fullmatch(r"\[(\d)\]", button):
    new_state = state * 10 + int(m[1])
  elif m := re.fullmatch(r"\[\*(\d+)\]", button):
    new_state = state * int(m[1])
  elif m := re.fullmatch(r"\[/(\d+)\]", button):
    new_state = state // int(m[1])
  elif m := re.fullmatch(r"\[(\d+)->(\d+)\]", button):
    new_state = int(str(state).replace(m[1], m[2]))
  else:
    raise ValueError(f"unknown button {button}")
  if len(str(new_state)) > 4:
    return state
  return new_state


assert apply_button(10, "[bksp]") == 1
assert apply_button(101, "[bksp]") == 10
assert apply_button(0, "[bksp]") == 0
assert apply_button(123, "[oct]") == 173
assert apply_button(173, "[oct]") == 255
assert apply_button(0, "[3]") == 3
assert apply_button(3, "[3]") == 33
assert apply_button(0, "[*11]") == 0
assert apply_button(123, "[*11]") == 1353
assert apply_button(118, "[/7]") == 16
assert apply_button(101, "[1->8]") == 808
assert apply_button(0, "[0->8]") == 8
assert apply_button(4096, "[*2]") == 8192
assert apply_button(8192, "[*2]") == 8192


def bfs(start: int, buttons, max_steps: int) -> set[int]:
  seen = {start}
  nodes = {start}
  for step in range(max_steps):
    nodes = {apply_button(s, b) for s in nodes for b in buttons} - seen
    if len(nodes) == 0:
      print(f"Finised iterating after {step} steps")
      return seen
    seen |= nodes
  return seen


if __name__ == "__main__":
  with open(sys.argv[1]) as f:
    buttons = f.read().split()
  reachable = bfs(0, buttons, 3)
  print("part1:", sum(reachable))
  print("part2:", sum(bfs(0, buttons=buttons, max_steps=100)))
