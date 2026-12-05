from pathlib import Path

ROOT = Path(__file__).resolve().parents[0]
print(ROOT)

counts = {}

with open(ROOT / "input.txt", "r", encoding="utf-8") as file:
    for line in file:
        if line.replace("\n", "") in counts:
            counts[line.replace("\n", "")] = counts[line.replace("\n", "")] + 1
        else:
            counts[line.replace("\n", "")] = 1

sorted_dict = dict(sorted(counts.items(), key=lambda item: item[1], reverse=True)) 
print(sorted_dict)

print(int(list(sorted_dict)[-1]) * int(list(sorted_dict)[-2]) * int(list(sorted_dict)[-3]))
