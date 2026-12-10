print("Hello MoonLab")

row = 2
col = 1

print("start", (row,col), sep = ':') #sep用来控制print输出的多个内容之间使用什么符号分隔（默认空格）

col = col + 2
row = row + 1

print("After moving", (row,col), sep = ':') #习惯：逗号后面空一格出来
