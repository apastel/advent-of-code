from advent.load import read_input
from collections import Counter


# counts = Counter(read_input())

# print(counts)

program = "r" * 300 + "v" * 204 + "b" * 103 + "y" * 192 + "o" * 268
map = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
total_distance = 0
current_color = "r"
for next_color in program:
    distance = abs(map[next_color] - map[current_color])
    if map[next_color] > map[current_color]:
        total_distance += distance
    else:
        total_distance += len(map) - distance
    current_color = next_color

print(total_distance)