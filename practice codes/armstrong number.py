num = int(input("Enter a Number"))
new = len(str(num))
sum_of=sum(int(digit)**new for digit in str(num))
if sum_of == num:
    print("its an armstrong")
else:
    print("its not an armstrong number")

