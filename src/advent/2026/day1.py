from advent.load import read_input

ids = [int(x) for x in read_input()]
counts = []
for id in ids:
    counts.append([id, ids.count(id)])

counts.sort(key=lambda x: x[1])
print(counts)
