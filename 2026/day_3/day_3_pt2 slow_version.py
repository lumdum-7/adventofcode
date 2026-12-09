from pathlib import Path
import math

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

    vertices_distance = {}
    
    for row in trees:
        for column in trees.get(row):
             for next_row in trees:
                 for next_column in trees.get(next_row):
                     if (row, column) != (next_row, next_column):
                        distance = ((next_column - column)**2) + ((next_row - row)**2)
                        vertices_distance[(row,column,next_row,next_column)] = distance 

    square_list = []

    for i in vertices_distance:
        #print(i)
        for j in vertices_distance:
            if (i[2],i[3]) == (j[0],j[1]) and (i[0],i[1]) != (j[2],j[3]) and vertices_distance.get(i) == vertices_distance.get(j):
                for k in vertices_distance:
                    if (j[2],j[3]) == (k[0],k[1]) and (j[0],j[1]) != (k[2],k[3]) and vertices_distance.get(k) == vertices_distance.get(j):
                        for l in vertices_distance:
                            if (k[2],k[3]) == (l[0],l[1]) and (k[0],k[1]) != (l[2],l[3]) and (l[2],l[3]) == (i[0], i[1]) and vertices_distance.get(k) == vertices_distance.get(l):
                                
                                #print(i,j,k,l)
                                diagonal1_distance = ((i[3] - k[3])**2) + ((i[2] - k[2])**2)
                                #print(diagonal1_distance)

                                diagonal2_distance = ((i[0] - k[0])**2) + ((i[1] - k[1])**2)
                                #print(diagonal2_distance)

                                if i[2] < i[0] or (i[2] == i[0] and i[3] < i[1]):
                                    i = (i[2],i[3],i[0],i[1])
                                if j[2] < j[0] or (j[2] == j[0] and j[3] < j[1]):
                                    j = (j[2],j[3],j[0],j[1])
                                if k[2] < k[0] or (k[2] == k[0] and k[3] < k[1]):
                                    k = (k[2],k[3],k[0],k[1])
                                if l[2] < l[0] or (l[2] == l[0] and l[3] < l[1]):
                                    l = (l[2],l[3],l[0],l[1])
                                
                                if sorted([i,j,k,l]) not in square_list and diagonal1_distance == diagonal2_distance:
                                    squares += 1
                                    #print(sorted([i,j,k,l]))
                                    square_list.append(sorted([(i[0], i[1]),(i[2], i[3]),(k[0],k[1]),(k[2],k[3])]))

    #print(vertices_distance)
    #print(trees)
    print(squares)
    print(set(map(tuple, square_list)))