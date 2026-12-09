from pathlib import Path
import math

ROOT = Path(__file__).resolve().parents[0]

squares = 0
square_list = []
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
                    #print("--------------")
                    #print("top left: " + str(row), str(column))
                    #print("top right: " + str(row), str(next_column))

                    if (next_column - column) + row in trees:
                        if column in trees.get((next_column - column) + row):
                            if (next_column) in trees.get((next_column - column) + row):
                                squares += 1
                                points = sorted( [(row, column), (row, next_column), ((next_column - column) + row, column), ((next_column - column) + row, next_column)])
                                square_list.append(points)
                                #print("found a square")

    vertices_distance = {}
    
    for row in trees:
        for column in trees.get(row):
             for next_row in trees:
                 for next_column in trees.get(next_row):
                     if (row, column) != (next_row, next_column):
                        if ((next_row - row) != 0) and ((next_column - column) != 0) and (next_row,next_column,row,column) not in vertices_distance:
                            distance = ((next_column - column)**2) + ((next_row - row)**2)
                            slope = (next_column - column)/(next_row - row)
                            vertices_distance[(row,column,next_row,next_column)] = [math.sqrt(distance),slope, -1/slope]
    
    #vertices_distance = {(0,3,3,0): vertices_distance[0,3,3,0]}

    for i in vertices_distance:
        #print(i, vertices_distance.get(i))
        second_point_x = round(i[2] + (vertices_distance.get(i)[0]/ math.hypot(1,vertices_distance.get(i)[2]) ),5)
        second_point_y = round(i[3] + ((vertices_distance.get(i)[2] * vertices_distance.get(i)[0])/ math.hypot(1,vertices_distance.get(i)[2])),5)
        
        if second_point_x in trees and second_point_y in trees.get(second_point_x):
            third_point_x = round(i[0] + (vertices_distance.get(i)[0]/ math.hypot(1,vertices_distance.get(i)[2]) ),5)
            third_point_y = round(i[1] + ((vertices_distance.get(i)[2] * vertices_distance.get(i)[0])/ math.hypot(1,vertices_distance.get(i)[2])),5)
            
            if third_point_x in trees and third_point_y in trees.get(third_point_x):
                points = sorted( [(i[2], i[3]), (i[0], i[1]), (int(second_point_x), int(second_point_y)), (int(third_point_x), int(third_point_y))])
                square_list.append(points)
                print(points)

    distinct_square_list = set(map(tuple, square_list))
    print(len(distinct_square_list))

    #{((0, 3), (3, 0), (3, 6), (6, 3))}


