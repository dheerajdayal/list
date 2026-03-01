#Second Largest Number in a List
lst = [2,4,6,8,9,4,3,1,4,8,9,34356,576,878,244,1234,346,67344,1233,123]
unique_lst = list(set(lst))
unique_lst.sort(reverse=True)
print(unique_lst)
second_largest = unique_lst[1]
print(second_largest)

#using loop
largest=second_largest=float('-inf' )
for num in lst:
    if num>largest:
        second_largest=largest
        largest=num
    elif num>second_largest and num!=largest:
        second_largest=num
print(second_largest)
