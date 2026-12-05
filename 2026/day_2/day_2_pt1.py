from pathlib import Path

ROOT = Path(__file__).resolve().parents[0]
print(ROOT)

sum = 0
order = 'roygbv'

prev_index = 0

with open(ROOT / "input.txt", "r", encoding="utf-8") as file:
    line = file.readline().rstrip("\r\n")
    for i in line:
        print(i)
        next_index = order.index(i)
        if next_index > prev_index:
            sum += (next_index - prev_index)
        elif next_index == prev_index:
            sum += 6
        else:
            sum += 5-prev_index+next_index+1
        prev_index = next_index
print(sum)


