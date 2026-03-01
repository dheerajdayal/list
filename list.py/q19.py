#Largest Number in a List
list=[3,5,77,6,9,564,3,32]
print(min(list))
print(max(list))



#using loop 
largest_num=list[0]
for i in list:
    if i > largest_num:
        largest_num =i
print(largest_num)