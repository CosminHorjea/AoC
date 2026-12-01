import sys
from collections import Counter
from math import prod

input_file = sys.argv[1]

with open(input_file, "r") as f:
    freq = Counter(int(x) for x in f)

    ranked = [k for k, _ in freq.most_common()]

    print("part1:", prod(ranked[:3]))
    print("part2:", prod(ranked[-3:]))
