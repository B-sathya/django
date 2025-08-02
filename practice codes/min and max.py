thislist = [2,3,45,34,56]
smallest = thislist[0]
largest = thislist[0]
for i in thislist:
        if i<smallest:
            smallest=i
        if i>largest:
              largest = i
print(f"the min val is:{smallest}")
print(f"the max val is:{largest}")




