grid = [
    [0, 0, 0, 1, 0],
    [0, 0, 1, 0, 0],
    [0, 0, 1, 0, 0],
    [0, 0, 0, 0, 1],
    [0, 0, 0, 0, 0]
]

row = 4
col = 0

#知道地图的尺寸
rows = len(grid) #有多少行
cols = len(grid[0]) #第一行有多少列

print("Start:", (row, col))

#增量--代表移动
dr = 1
dc = 0

next_row = row + dr
next_col = col + dc

print("Target:", (next_row, next_col)) #候选位置，而不是机器人已经到达的位置

#这里是<而不是<=，debug
if not(0 <= next_row < rows and 0 <= next_col < cols): # not的优先级比and以及比较运算符高
    print("Out of boundary")

elif grid[next_row][next_col] == 1:
    print("Obstacle detected")

else:
    row = next_row   
    col = next_col
    print("Move successfully") 

print("Final position:", (row, col))           



