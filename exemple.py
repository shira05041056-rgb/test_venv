# def remove_duplicates(lst):
#     lst = set(lst)
#     return list(lst)

# def count_unique_elements(lst):
#     lst = set(lst)
#     counter = 0
#     for i in lst:
#         counter += 1
#     return counter

# def common_elements(lst1, lst2):
#     res = set(lst1).intersection(set(lst2))
#     return list(res)


# def elements_in_only_one(lst1, lst2):
#     res = set(lst1).symmetric_difference(set(lst2))
#     return list(res)
    

# def is_subset(lst1, lst2):
#     return set(lst1).issubset(set(lst2))


# def unique_characters(str1):
#     return len(set(str1)) == len(str1)


# def first_repeated_element(lst):
#     was_in = set()
#     for item in lst:
#         if item in was_in:
#             return item
#         was_in.add(item)
#     return None

# def distinct_words(str1):
#     for_res = set()
#     for w in str1.split():
#         for_res.add(w.lower())
#     return len(for_res)


# def pair_sum_exists(lst, target):
#     func_set = set()
#     for num in lst:
#         complement = target - num
#         if complement in seen:
#             return True
#         func_set.add(num)
#     return False

