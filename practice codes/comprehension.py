prime = [2,3,45,34,56]
p1 = [i for i in prime if [d for d in range(2,i) if i%d ==0]]
print (p1)