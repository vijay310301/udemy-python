from functools import reduce

# 1 Capitalize all of the pet names and print the list
my_pets = ['sisi', 'bibi', 'titi', 'carla']

myPets = map(lambda item: item.capitalize(), my_pets)

print("myPets", list(myPets))


# 2 Zip the 2 lists into a list of tuples, but sort the numbers from lowest to highest.
my_strings = ['a', 'b', 'c', 'd', 'e']
my_numbers = [5, 4, 3, 2, 1]
zip_result = list(zip(my_strings, sorted(my_numbers)))
print(zip_result)


# 3 Filter the scores that pass over 50%
scores = [73, 20, 65, 19, 76, 100, 88]


def filter_scores(score):
    return score > 50


filtered_scores = list(filter(filter_scores, scores))
print(filtered_scores)


# 4 Combine all of the numbers that are in a list on this file using reduce (my_numbers and scores). What is the total?
total = reduce(lambda acc, item: acc + item, my_numbers + filtered_scores, 0)
print(total)
