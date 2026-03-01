#Smallest Number in a List
list=[2,5,3,4,7,9]
smallest_num=min(list)
print(smallest_num)


#using loop
smallest_num=list[0]
for i in list:
    if i < smallest_num:
      smallest_num=i
print(smallest_num)