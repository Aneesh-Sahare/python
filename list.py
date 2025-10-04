list = [1,2,3,4,5,6,7,8,9,10]

list1=list
list2=list[:]
list1[1]=20
list2[1]=30

print("list1=",list1)
print("list2=",list2)

list3=list[0:5]
print("list3=",list3)