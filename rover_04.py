grid = [
    [0, 0, 0, 1, 0],
    [0, 0, 1, 0, 0],
    [0, 0, 1, 0, 0],
    [0, 0, 0, 0, 1],
    [0, 0, 0, 0, 0]
]

#计算位置 → 判断边界 → 判断障碍
#最终行坐标 最终列坐标 运动状态
def move(grid, row, col, dr, dc):
    rows = len(grid)
    cols = len(grid[0])

    next_row = row + dr
    next_col = col + dc

    if not(0 <= next_row < rows and 0 <= next_col < cols):
        return row, col, "Out of boundary"

    elif grid[next_row][next_col] == 1:
        return row, col, "Obstacle detected"

    else:
        return next_row, next_col, "Move successfully" #更新坐标    

row = 3
col = 3
print("Start:", (row, col))

row, col, status = move(grid, row, col, 0, 1)
print(status) #print()默认结尾自带 `end='\n'`
print("Current position:", (row, col))

row, col, status = move(grid, row, col, 1, 0)
print(status)
print("Current position:", (row, col))

# new task
row = 3
col = 3
print("New Start:", (row, col))

row, col, status = move(grid, row, col, 0, 1)
print(status)
print("Current position:", (row, col))

row, col, status = move(grid, row, col, 1, 0)
print(status)
print("Current position:", (row, col))

row, col, status = move(grid, row, col, 0, 1)
print(status)
print("Current position:", (row, col))

row, col, status = move(grid, row, col, 0, 1)
print(status)
print("Current position:", (row, col))