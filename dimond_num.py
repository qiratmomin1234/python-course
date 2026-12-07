rows = int(input("Enter the number of rows: "))
num = 1
for i in range(1, rows + 1):
    print(" " * (rows - i), end="")
    for j in range(1, 2*i):
        print(j, end="")
    print()

for i in range(rows - 1, 0, -1):
    print(" " * (rows - i), end="")
    for j in range(1, 2*i):
        print(j, end="")
    print()