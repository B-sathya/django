n = int(input("Enter any number :"))
fac=1
sum=1
for i in range(1,n+1):
    fac= fac*i  
    sum+=fac
print(fac,"is the factorial of",n)