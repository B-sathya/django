text = str(input("Enter Any Word:"))
fre = {}
value =1
for i in text:
    if i in fre:
        fre[i]+=1
    else:
        fre[i]=1
for j in fre:
    print(j,"-",fre[j])
