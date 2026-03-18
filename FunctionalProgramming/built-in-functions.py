# map

from functools import reduce


new_list = [1, 2, 3]
result = list(map(lambda item: item*10, new_list))
print(result)

# filter
filter_result = list(filter(lambda item: item % 2 != 0, new_list))
print(filter_result)

# zip
zip_result = list(zip(new_list, ['a', 'b', 'c']))
print(zip_result)

# reducer


def accumulator(acc, item):
    print(f"Accumulator called with {acc} and {item}")
    return acc + item


print(reduce(accumulator, new_list, 0))
