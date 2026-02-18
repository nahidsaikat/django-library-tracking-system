import random
rand_list = [random.randint(1, 20) for _ in range(10)]

list_comprehension_below_10 = [val for val in rand_list if val < 10]

list_comprehension_below_10 = list(filter(lambda a: a < 10, rand_list))
