from pathlib import Path

ROOT = Path(__file__).resolve().parents[0]
print(ROOT)

sum = 0
order = 'roygbv'

prev_index = 0
counts = {}

with open(ROOT / "input.txt", "r", encoding="utf-8") as file:
    line = file.readline().rstrip("\r\n")
    list = list(line)
    
    for i in list:
        counts[i] = counts.get(i, 0) + 1 

    print(counts)

    sum = counts.get(order[prev_index]) * 6
    print(sum)
    print(len(order))

    for next_index in range(len(order) - 1, 0, -1):
        print("next index: " + str(prev_index))
        print("next index: " + str(next_index))
        print("letter: " + order[next_index])
        print("Count of letter: " + str(counts.get(order[next_index])))

        if order[next_index] in counts:
            if next_index > prev_index:
                sum += (next_index - prev_index)
            else:
                sum += 5-prev_index+next_index+1
            if counts.get(order[next_index ]) > 1:
                sum+= len(order) * (counts.get(order[next_index ]) - 1)

            prev_index = next_index
        print("sum: " + str(sum))

    print(sum)
        
    
#    sum =  (counts.get('r') * 6) \
#        + ((counts.get('v')-1) * 6) + 5  \
#            + ((counts.get('b')-1) * 6)  \
#                + ((counts.get('g')-1) * 6) \
#                    + ((counts.get('y')-1) * 6)
#                        + ((counts.get('o')-1) * 6)

    #for i in line:
    #    print(i)
    #    next_index = order.index(i)
    #    if next_index > prev_index:
    #        sum += (next_index - prev_index)
    #    elif next_index == prev_index:
    #        sum += 6
    #    else:
    #        sum += 5-prev_index+next_index+1
    #    prev_index = next_index
#print(sum)


