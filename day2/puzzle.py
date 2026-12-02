# Waypoints pattern:
# roygbv
# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv...
#
# The pattern repeats indifinitely
# Robot always goes to the very next waypoint of the indicated color.
#
# - Robot with program `roygbv` travels a distance of `11`
# - Robot with program `vbgyor` travels a distance of `30`
# - Robot with program `vvvvvv` travels a distance of `35`

# <Curr><Dest>: <distance>
from collections import Counter

distances = {
  "ro": 1,
  "ry": 2,
  "rg": 3,
  "rb": 4,
  "rv": 5,
  "rr": 6,
  "oy": 1,
  "og": 2,
  "ob": 3,
  "ov": 4,
  "or": 5,
  "oo": 6,
  "yg": 1,
  "yb": 2,
  "yv": 3,
  "yr": 4,
  "yo": 5,
  "yy": 6,
  "gb": 1,
  "gv": 2,
  "gr": 3,
  "go": 4,
  "gy": 5,
  "gg": 6,
  "bv": 1,
  "br": 2,
  "bo": 3,
  "by": 4,
  "bg": 5,
  "bb": 6,
  "vr": 1,
  "vo": 2,
  "vy": 3,
  "vg": 4,
  "vb": 5,
  "vv": 6,
}

def calculate(program, curr='r') -> int:
  total_dist = 0

  for i in range(len(program)):
    dest = program[i]
    total_dist += distances[curr+dest]
    curr = dest
  return total_dist

program = ''
reorganized = ''

if program == '':
  with open("./input.txt", "r") as f:
    for line in f:
      program = line

counts = Counter(list(program))

for c in 'rvbgyo': #optimal order
  reorganized += c * counts[c]

# print(reorganized)

print(f"Step 1: {calculate(program)}; Step 2: {calculate(reorganized)}")

# curr = 'r'
# dest = None
# total_dist = 0

# for i in range(len(program)):
#   dest = program[i]
#   total_dist += distances[curr+dest]
#   curr = dest
# print(total_dist)
