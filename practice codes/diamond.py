rows = 5

# Top half
for i in range(1, rows + 1):
    # spaces
    for s in range(rows - i):
        print(" ", end="")
    # stars
    for j in range(2 * i - 1):
        print("*", end="")
    print()  # move to next line

