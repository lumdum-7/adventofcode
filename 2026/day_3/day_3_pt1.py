from pathlib import Path

ROOT = Path(__file__).resolve().parents[0]

squares = 0
trees = {}
row_order = 0

with open(ROOT / "input.txt", "r", encoding="utf-8") as file:

    for line in file:
        trees[row_order] = []
        column_order = 0
        
        for i in line:
            if i == "#":
                trees[row_order].append(column_order)
            column_order += 1
        
        row_order += 1
    
    print("rows: " + str(row_order))
    print("columns: " + str(column_order))
    
    for row in trees:
        for column in trees.get(row):
            for next_column in trees.get(row)[1:]:
                if column < next_column:
                    print("--------------")
                    print("top left: " + str(row), str(column))
                    print("top right: " + str(row), str(next_column))

                    if (next_column - column) + row in trees:
                        if column in trees.get((next_column - column) + row):
                            if (next_column) in trees.get((next_column - column) + row):
                                squares += 1
                                print("found a square")

    print(trees)
    print(squares)



