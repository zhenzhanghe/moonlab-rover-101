grid = [
    [0,0,0,1,0],
    [0,0,1,0,0],
    [0,0,1,0,0],
    [0,0,0,0,1],
    [0,0,0,0,0]
]

row = 3
col = 3

print("Rover position:", (row, col))
print("current terrain:", grid[row][col])
print("above terrain:", grid[row - 1][col])
print("right terrain:", grid[row][col + 1])

grid[3][4] = 0
print("right terrain now:", grid[row][col + 1])


