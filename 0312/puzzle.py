lines = None
length = None

infile = './input.txt'
# infile = './example.txt'

with open(infile, 'r') as f:
  lines = f.readlines()
  lines = [l.strip() for l in lines]

# Check that the input is a rectangle => every line should be the same length
for l in lines:
  if not length:
    length = len(l)
    continue
  if len(l) != length:
    raise Exception("Not all lines have the same length")

pos = []
for row, l in enumerate(lines):
  for col, c in enumerate(l):
    if c == '#':
      pos.append((row, col))

def count_squares(points: list[tuple[int, int]]) -> int:
  point_set = set(points)
  n = len(points)
  total = 0

  for i in range(n):
    x1, y1 = points[i]
    for j in range(i + 1, n):
      x2, y2 = points[j]
      dx = abs(x1 - x2)
      dy = abs(y1 - y2)

      if dx == 0 or dx != dy:
        continue

      c3 = (x1, y2)
      c4 = (x2, y1)
      if c3 in point_set and c4 in point_set:
        total += 1
  # each square is counted twice (2 diagonals)
  return total // 2

# including rotated
def count_all_squares(points: list[tuple[int, int]]) -> int:
  point_set = set(points)
  n = len(points)
  total = 0

  for i in range(n):
    x1, y1 = points[i]
    for j in range(i + 1, n):
      x2, y2 = points[j]

      dx = x2 - x1
      dy = y2 - y1

      p3 = (x1 - dy, y1 + dx)
      p4 = (x2 - dy, y2 + dx)
      if p3 in point_set and p4 in point_set:
        total += 1
      
      p5 = (x1 + dy, y1 - dx)
      p6 = (x2 + dy, y2 - dx)
      if p5 in point_set and p6 in point_set:
        total += 1
  # each square is counted 4 times (each pair (i, j) is checked once)
  return total // 4

print(f"axis-aligned: {count_squares(pos)}")
print(f"all squares: {count_all_squares(pos)}")
