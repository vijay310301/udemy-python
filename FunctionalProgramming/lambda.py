my_list = [5, 4, 3]

squared_list = map(lambda item: item * item, my_list)
print((squared_list))
print(list(squared_list))


# List Sorting
a = [(0, 2), (4, 3), (9, 9), (-1, -1)]
a.sort(key=lambda key: key[0])
print(a)
