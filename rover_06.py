# import matplotlib.pyplot as plt

# plt.plot([0,1,2],[0,1,4])
# plt.show()

import matplotlib.pyplot as plt # import 包.模块 as 别名；整个模块拿进来, 使用：plt.imshow()、plt.plot()，必须带上别名
from pathlib import Path # from 包 import 里面的类/函数；只从 pathlib 包里拿出 Path 这个类, 直接写 Path(...)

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



# rover_06.py新增

plt.figure(figsize = (6, 6)) #新建画布,注明尺寸

# imshow -- image show 输入一个二维数组（网格grid）,把里面每一个数字映射成颜色,画成一张图 -- 二维地图转换为图像(图片)
# 0.1、画地图
plt.imshow(
    grid,
    cmap = "Reds", # Greys:灰度图，数值小偏白、大偏黑
    vmin = 0,
    vmax = 1, #规定数值 0 对应最浅，1 对应最深
    origin = "upper" #坐标 (0, 0) 放在左上角
)


# Matplotlib 的绘图函数使用 (x, y), 我们的机器人一直使用 (row, col)

path_rows = []
path_cols = []

for r, c in path:
    path_rows.append(r)
    path_cols.append(c)

# 0.2、画轨迹，imshow和plot都是添加绘图元素，不会直接弹出图片
plt.plot(
    path_cols, # x,不要弄错，这里很容易错
    path_rows, # y
    color = "royalblue",
    marker = "o", # 每一个路径点画一个圆圈标记(每个轨迹点的形状)
    linewidth = 2,
    label = "Rover path" # 这条线的名字,plt.legend()就能显示图例
)

# 1、标记起点和终点,画散点
plt.scatter(
    path_cols[0],
    path_rows[0],
    color = "green",
    s = 100, #点的大小
    label = "Start",
    zorder = 3 # 控制图层顺序: imshow 0 ; plot 1; 这里设置为3
)

#[-1]：最后一个元素
plt.scatter(
    path_cols[-1],
    path_rows[-1],
    color = "purple",
    s = 100, #点的大小
    label = "End",
    zorder = 3 # 控制图层顺序: imshow 0 ; plot 1; 这里设置为3
)

# 2、添加标题、坐标轴和图例
plt.title(f"MoonLab - Lunar Rover \nSpace Exploration | Successfully move {successful} times") 
# f-string 就是在字符串引号前面加一个 f，里面用 {变量名} 直接插变量 ; f"普通文字 {变量}"
# 遇到 \n，文字在这里断成新一行

plt.xlabel("Column")
plt.ylabel("Row")
# 设置 x 轴上刻度标记(就是x轴下面显示的数字)
plt.xticks(range(len(grid[0]))) #range(n)生成从 0 开始、到 n-1 的整数序列：0,1,2,...,n-1
plt.yticks(range(len(grid)))

plt.legend()
plt.tight_layout() # 自动调整边距，防止标题、标签被截断

# 3、保存科研图片
# 根据当前 Python 文件所在的位置，将图片保存在项目的results文件夹中
# dpi=300 用于导出较高分辨率的图片
output = Path(__file__).parent / "results" / "rover_path.png" #__file__：Python 内置变量，代表当前这个 `.py` 文件的路径
output.parent.mkdir(exist_ok=True)
plt.savefig(output, dpi=300) #要在plt.show()之前保存，否则有时候会存空白;每次savefig都会覆盖同名旧文件
print("Figure saved:", output) #output这里，是一个 pathlib.Path 路径对象


plt.show()
