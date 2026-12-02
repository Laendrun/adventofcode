from collections import Counter
import math

with open("./input.txt", "r") as f:
  numbers = [int(line.strip()) for line in f if line.strip()]

counts = Counter(numbers)

top_three = [num for num, count in counts.most_common(3)]

result = math.prod(top_three)
print(f"Step 1: {result}")

last_three = [num for num, count in counts.most_common()[:-3-1:-1]]
result = math.prod(last_three)

print(f"Step 2: {result}")