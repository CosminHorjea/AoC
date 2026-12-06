from typing import Any
import re
import sys
from collections import defaultdict

with open(sys.argv[1], "r") as f:
  lines = f.readlines()


def get_nums(line):
  return list(map(int, re.findall(r"\d+", line)))


def read_graph(lines: list[str]):
  graph = defaultdict(list)
  for line in lines:
    line = line.strip()
    nums = get_nums(line)
    graph[nums[0]].extend(nums[1:])
    for i in range(1, len(nums)):
      graph[nums[i]].append(nums[0])
  return graph


def remove_nodes(graph, lower_deg):
  for node in lower_deg:
    graph.pop(node, None)
    for neighbours in graph.values():
      while node in neighbours:
        neighbours.remove(node)


def find_middle(graph: defaultdict[Any, list]):
  while len(graph) > 1:
    lower_deg = []
    for node, values in graph.items():
      if len(values) < 4:
        lower_deg.append(node)
    remove_nodes(graph, lower_deg)

  return next(iter(graph.keys()))


graph = read_graph(lines)
print(graph)
max_neighbours = 0

sol = find_middle(graph)

print("part1", sol)

# 1201 low
# 631 low
