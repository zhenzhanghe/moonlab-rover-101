grid = [
    [0, 0, 0, 1, 0],
    [0, 0, 1, 0, 0],
    [0, 0, 1, 0, 0],
    [0, 0, 0, 0, 1],
    [0, 0, 0, 0, 0]
]

def move(grid, row, col, dr, dc):
    rows = len(grid) #每一个元素是一行，问行的个数(元素的个数)
    cols = len(grid[0])

    next_row = row + dr
    next_col = col + dc

    if not(0 <= next_row < rows and 0 <= next_col < cols):
        return row, col, "Out of boundary"

    elif grid[next_row][next_col] == 1:
        return row, col, "Obstacle detected"

    else:
        return next_row, next_col, "Move successfully" #更新坐标    

row = 0
col = 0

#相比列表，元组里的元素不可修改，常用于表示固定的量
right = (0, 1)
down = (1, 0)
left = (0, -1)
up = (-1, 0)

commands = [
    up,
    down,
    down,
    down,
    right,
    right,
    right,
    right,
    down,
    right
]

path = [(row, col)] #是轨迹列表,利用append()
print("Start:", (row, col))

for dr, dc in commands:           #commands需要是一个可迭代对象，每一项得有两个元素
    old_position = (row, col)     #每次移动前，保存机器人的原始位置
    row, col, status = move(grid, row, col, dr, dc) 
    print(status)
    print("Current position:", (row, col))

    if (row, col) != old_position:
        path.append((row, col)) #移动成功，记录新位置，加到末尾

#加一些统计信息
attempts = len(commands)
successful = len(path) - 1
failed = attempts - successful

print("Path:", path)
print("Total attempts:", attempts)
print("Successful moves:", successful)
print("Failed moves:", failed)        

#现在只有简单的移动次数，但日后这类统计会逐渐升级为任务成功率、路径长度、能量消耗、风险值等科研指标