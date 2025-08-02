n1 = int(input("Enter first Number:"))
n2 = int(input("Enter second Numebr:"))
for i in range(1,min(n1,n2)+1):
    if n1%i==0 and n2%i==0:
        hcf =i
print("HCF of",n1,n2,"is",hcf)
lcm = (n1*n2)/hcf
print("lcm of",n1,n2,"is",lcm)

        