list_1 = [char for char in "Hellllllo"]
print("list_1:", list_1)

list_2 = [num for num in range(0, 100)]
print("list_2:", list_2)

list_3 = [num**2 for num in range(0, 100)]
print("list_3:", list_3)

list_4 = [num**2 for num in range(0, 100) if num % 2 == 0]
print("list_4:", list_4)


# Set comprehension --> It removes the duplicate and it is unordered
set_1 = {char for char in "VIJJAY"}
print("set_1:", set_1)  # {'A', 'Y', 'J', 'V', 'I'}

# Dictionary comprehension

sample_dict = {"a": 1, "b": 2, "c": 3}
dict_1 = {key: value**2 for key, value in sample_dict.items()}
print("dict_1:", dict_1)  # {'a': 1, 'b': 4, 'c': 9}

dict_1 = {num: num**2 for num in range(0, 100) if num % 2 == 0}
print("dict_1:", dict_1)


# Duplicates list
my_list = ["a", "b", "c", "a", "d", "b"]
ans = {item for item in my_list if my_list.count(item) > 1}
print("ans:", list(ans))  # ['a', 'b']
