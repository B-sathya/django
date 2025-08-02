list0 = ["mango","orange","grapes","mago","orange","grapes"]
list1 =[]
for i in list0:
    if i not in list1:
        list1.append(i)
print(list1)
print(set(list0))