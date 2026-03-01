#9. Interchange First and Last Element
lst = [10, 20, 30, 40, 50]


i, j = 0,-1

lst[i], lst[j] = lst[j], lst[i]

print("List after swapping:", lst)