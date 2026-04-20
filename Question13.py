#Print only even numbers from [1, 2, 3, 4, 5, 6, 7, 8, 9].





list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9]
list2 = []
for num in list1:
    if num%2 == 0:
        list2.append(num)



print(list2)