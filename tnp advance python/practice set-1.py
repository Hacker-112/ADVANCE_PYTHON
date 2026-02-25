# 1...Find common element between two lists using set.
# list1=[1,2,3,4,5]
# list2=[3,4,5,6,7]
# common=set(list1) & set(list2)
# print(common)

#2...Remove duplicate words from a sentence using set
# sentence = "this is a test sentence with duplicate words"
# words = sentence.split()
# unique_words = set(words)
# print("Unique words:", unique_words)


#3...check if two strings are anagrams using sets and logic 
# a=input("Enter first string: ")
# b=input("Enter second string: ")
# if sorted(a) == sorted(b):
#     print("The strings are anagrams.")
# else:
#     print("The strings are not anagrams.")

#4...find elements present in first list but not in second list
# list1=[1,2,3,4,5]
# list2=[3,4,5,6,7]
# diff=set(list1)-set(list2)
# print("Elements present in first list but not in second:", diff)

#5...check if all character in a string are unique using set
# s = input("Enter a string: ")
# if len(s) == len(set(s)):
#     print("All characters in the string are unique.")
# else:
#     print("Some characters in the string are repeated.")

#6...count number of distint elements in a list using set
# lst = [1, 2, 3, 4, 5, 1, 2, 3]
# distinct_count = len(set(lst))
# print("Number of distinct elements in the list:", distinct_count)

#7...find symmetric difference between two sets without built-in methods
# set1 = {1, 2, 3, 4, 5}
# set2 = {4, 5, 6, 7, 8}
# sym_diff = (set1 - set2) | (set2 - set1)
# print("Symmetric difference between the two sets:", sym_diff)

#8...Remove common characters from two strings using set
# str1 = input("Enter first string: ")
# str2 = input("Enter second string: ")
# common_chars = set(str1) & set(str2)
# result_str1 = ''.join([char for char in str1 if char not in common_chars])
# result_str2 = ''.join([char for char in str2 if char not in common_chars])
# print("String 1 after removing common characters:", result_str1)
# print("String 2 after removing common characters:", result_str2)

#9...check if one set is a subset of another without built-in functions
# set1 = {1, 2, 3}
# set2 = {1, 2, 3, 4, 5}
# is_subset = all(elem in set2 for elem in set1)
# if is_subset:
#     print("Set1 is a subset of Set2.")
# else:
#     print("Set1 is not a subset of Set2.")

#10...find repeated elements in a lisy using set
# lst = [1, 2, 3, 4, 5, 1, 2, 3]
# seen = set()
# repeated = set()
# for num in lst:
#     if num in seen:
#         repeated.add(num)
#     else:
#         seen.add(num)
# print("Repeated elements in the list:", repeated)