# def is_prime(num):
#     """Checks if a number is prime."""
#     if num <= 1:
#         return False
#     for i in range(2, int(num**0.5) + 1):
#         if num % i == 0:
#             return False
#     return True



# def find_primes_in_range():
#     """Finds and prints prime numbers within a user-defined range."""
#     try:
#         lower_bound = int(input("Enter the lower bound of the range (e.g., 1): "))
#         upper_bound = int(input("Enter the upper bound of the range (e.g., 100): "))
#     except ValueError:
#         print("Invalid input. Please enter integers for the range.")
#         return

#     if lower_bound > upper_bound:
#         print("Error: Lower bound cannot be greater than the upper bound.")
#         return

#     prime_numbers = []
#     for num in range(lower_bound, upper_bound + 1):
#         if is_prime(num):
#             prime_numbers.append(num)

#     if prime_numbers:
#         print(f"Prime numbers between {lower_bound} and {upper_bound}:")
#         print(prime_numbers)
#     else:
#         print(f"No prime numbers found between {lower_bound} and {upper_bound}.")

# # Call the function to execute the program
# find_primes_in_range()


# def multiply_matrices(mat1, mat2):
#     rows1 = len(mat1)
#     cols1 = len(mat1[0])
#     rows2 = len(mat2)
#     cols2 = len(mat2[0])

#     if cols1 != rows2:
#         return "Invalid matrix multplication!"
    
#     result = [0 for _ in range(cols2) for _ in range(rows1)]

#     for i in range(rows1):
#         for j in range(cols2):
#             for k in range(cols1):
#                 result[i][j] += mat1[i][k] *  mat2[k][j]

#     return result

# matrix1 = [[1, 2, 3],
#            [4, 5, 6]]

# matrix2 = [[1, 2],
#            [3, 4],
#            [5, 6]]

# result_matrix = multiply_matrices(matrix1, matrix2)

# if isinstance(result_matrix, str):
#     print(result_matrix)

# else:
#     print("Result of matrix multiplication: ")
#     for row in result_matrix:
#      print(row)



# def transpose_matrix(matrix):
#     rows, cols = len(matrix), len(matrix[0])

#     result = [[0 for _ in range(rows)] for _ in range(cols)]

#     for i in range(rows):
#         for j in range(cols):
#             result[j][i] = matrix[i][j]
#     return result

# matrix = [
#     [1, 2, 3, 4],
#     [2, 3, 5, 6]
# ]

# transposed_matrix = transpose_matrix(matrix)

# for row in transposed_matrix:
#     print(row)



# def transpose_matrix(matrix):
#     rows, cols = len(matrix), len(matrix[0])

#     result = [[0 for _ in range(rows)] for _ in range(cols)]

#     for i in range(rows):
#         for j in range(cols):
#              result[j][i] = matrix[i][j]
#     return result


# matrix = [
#     [1, 2, 3, 4],
#     [2, 3, 5, 6]
# ]

# transposed_matrix = transpose_matrix(matrix)

# for row in transposed_matrix:
#     print(row)


# def Transpose_matrix(matrix):
#     rows, cols = len(matrix), len(matrix[0])
#     result = [[0 for _ in range(rows)] for _ in range(cols)]

#     for i in range(rows):
#         for j in range(cols):
#             result[j][i] = matrix[i][j]

#     return result

# matrix = [[1, 2, 3, 4, 5],
#           [0, 2, 2, 3, 1],
#           [9, 8, 7, 6, 5]]


# transpose_matrix = Transpose_matrix(matrix)

# for row in transpose_matrix:
#     print(row)





# # Read input string
# my_str = input("Enter a string: ")

# # Manually split the string into words (no split())
# words = []
# word = ""
# for char in my_str:
#     if char != ' ':
#         word += char
#     else:
#         if word != "":
#             words.append(word)
#             word = ""
# # Append the last word if not empty
# if word:
#     words.append(word)

# # Manually capitalize words (no capitalize())
# for i in range(len(words)):
#     w = words[i]
#     if len(w) > 0:
#         # First letter uppercase, rest lowercase
#         first = w[0].upper() if 'a' <= w[0] <= 'z' else w[0]
#         rest = ""
#         for ch in w[1:]:
#             if 'A' <= ch <= 'Z':
#                 rest += chr(ord(ch) + 32)  # Convert to lowercase
#             else:
#                 rest += ch
#         words[i] = first + rest

# # Manually sort the list of words (simple bubble sort)
# n = len(words)
# for i in range(n):
#     for j in range(0, n-i-1):
#         if words[j] > words[j+1]:
#             # Swap
#             words[j], words[j+1] = words[j+1], words[j]

# # Display the sorted words
# print("The sorted words are:")
# for word in words:
#     print(word)


# my_str = input("Enter the strings: ")

# words = []
# word = ""

# for char in my_str:
#     if char != ' ':
#         word += char
#     else:
#         if word != "":
#             words.append(word)
#             word = ""

# if word:
#     words.append(word)

# for i in range(len(words)):
#     w = words[i]
#     if len(w) > 0:
#         first = w[0].upper() if 'a' <= w[0] <= 'z' else w[0]
#         rest = ""
#         for ch in w[1:]:
#             if 'A' <= ch <= 'Z':
#                 rest += chr(word(chr) + 32)
#             else:
#                 rest += ch
#         words[i] = first + rest

# n = len(words)
# for i in range(n):
#     for j in range(0, n-i-1):
#         if words[j] > words[j+1]:
#             words[j], words[j+1]=words[j+1], words[j]

# print("The sorted words are: ")
# for word in words:
#     print(word)


# my_str = input("Enter a string: ")

# words = []
# word = ""

# for char in my_str:
#     if char != ' ':
#         word += char
#     else:
#         if word != "":
#             words.append(word)
#             word = ""

# if word:
#     words.append(word)


# for i in range(len(words)):
#     w = words[i]
#     if len(w) > 0:
#         first = w[0].upper() if 'a' <= w[0] <= 'z' else w[0]
#         rest = ""
#         for ch in w[1:]:
#             if 'A' <= ch <= 'Z':
#                 rest += chr(word(ch) + 32)
#             else:
#                 rest += ch
#         words[i] = first + rest

# n = len(words)
# for i in range(n):
#     for j in range(0, n-i-1):
#         if words[j] > words[j + 1]:
#             words[j], words[j +1] = words[j + 1], words[j]


# print("The sorted words are: ")
# for word in words:
#     print(word)

# my_str = input("Enter a string: ")
# words = []
# word = ""
# for char in my_str:
#     if char != ' ':
#         word += char
#     else:
#         if word != "":
#             words.append(word)
#             word = ""
# if words:
#     words.append(word)

# for i in range(len(words)):
#     w = words[i]
#     if len(w) > 0:
#         first = w[0].upper() if 'a' <= w[0] <= 'z' else w[0]
#         rest = ""
#         for ch in w[1:]:
#             if 'A' <= ch <= 'Z':
#                 rest += chr(word(ch) + 32)
#             else:
#                 rest += ch
#         words[i] = first + rest

# n = len(words)
# for i in range(n):
#     for j in range(0, n-i-1):
#         if words[j] > words[j + 1]:
#              words[j], words[j + 1] = words[j  + 1], words[j]

# print("The sorted words are: ")
# for word in words:
#     print(word)


# my_str = input("Enter a string: ")
# words = []
# word = ""
# for char in my_str:
#     if char != ' ':
#         word += char
#     else:
#         if word != "":
#             words.append(word)
#             word = ""

# if word:
#     words.append(word)

# for i in range(len(words)):
#     w = words[i]
#     if len(w) > 0:
#         first = w[0].upper if 'a' <= w[0] <= 'z' else w[0]
#         rest = ""
#         for ch in w[1:]:
#             if 'A' <= ch <= 'z':
#                 rest += chr(word(ch) + 32 )
#             else:
#                 rest += ch
#         words[i] = first + rest

# n = len(words)
# for i in range(n):
#     for j in range(0, n-i-1):
#         if words[j] > words[j + 1]:
#             words[j], words[j + 1] = words[j + 1], words[j]

# print("The sorted words are: ")

# for word in words:
#     print(word)



# my_str = input("Enter a string: ")

# words = [words.capitalize() for word in my_str.split()]
# words.sort()
# for word in words:
#     print(word)



#  # define punctuation
# punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''
#  # To take input from the user
# my_str = input("Enter a string: ")
#  # remove punctuation from the string
# no_punct = ""
# for char in my_str:
#     if char not in punctuations:
#        no_punct = no_punct + char
# # display the unpunctuated string
# print(no_punct)


# def is_disarium(number):
#     num_str = str(number)  # Convert number to string to access each digit
    
#     # Calculate the sum of digits powered to their respective positions
#     digit_sum = sum(int(digit) ** (index + 1) for index, digit in enumerate(num_str))
    
#     return digit_sum == number  # If sum equals original number, it's Disarium

# try:
#     num = int(input("Enter a number: "))  # Get input from user and convert to integer

#     if is_disarium(num):  # Call the function
#         print(f"{num} is a Disarium number.")
#     else:
#         print(f"{num} is not a Disarium number.")

# except ValueError:
#     print("Invalid input. Please enter a valid number.")





# def is_disarium(number):
#     num_str = str(number)

#     digit_sum = sum(int(digit) ** (index + 1) for index, digit in enumerate(num_str))

#     return digit_sum == number

# try:
#     num = int(input("Enter a number: "))

#     if is_disarium(num):
#         print(f"{num} is a disarium number.")
#     else:
#         print(f"{num} is not a disarium number. ")

# except ValueError:
#     print("Invalid input. Please enter a valid number. ")




# def is_disarium(number):
#     num_str = str(number)
#     digit_sum = 0
#     position = 1

#     for digit in num_str:
#         digit_sum += int(digit) ** position
#         position += 1

#     return digit_sum == number

# try:
#     num = int(input("Enter a number: "))

#     if is_disarium(num):
#         print(f"{num} is a Disarium number.")
#     else:
#         print(f"{num} is not a Disarium number.")

# except ValueError:
#     print("Invalid input. Please enter a valid number.")



# def is_disarium(number):
#     num_str = str(number)
#     digit_sum = 0
#     position = 1

#     for digit in num_str:
#         digit_sum += int(digit) ** position
#         position +=1
#     return digit_sum == number

# try:
#     num = int(input("Enter a number: "))

#     if is_disarium(num):
#         print(f"{num} is a disarium number. ")
#     else:
#         print("Invalid input, please enter a valid number. ")

# except ValueError:
#     print("Invalid input. please enter a valid numebr. ")


# def is_disarium(number):
#     num_str = str(number)
#     digit_sum = 0
#     position = 1

#     for digit in num_str:
#         digit_sum += int(digit) ** position
#         position += 1
#     return digit_sum = number

# try:
#     num = int(input("Enter the number: "))

#     if is_disarium(num):
#         print(f"{num} is disarium number")
#     else:
#         print(f"{num} is not disarium number")

# except ValueError:
#     print("Invalid input. plaese enter a valid number. ") 



# def is_disarium(number):
#     str_num = str(number)

#     digit_sum = sum(int(digit) ** (index + 1) for index, digit in enumerate(str_num))

#     return digit_sum == number

# try:
#     num = input("Enter the number: ")

#     if is_disarium(num):
#          print(f"{num} is disarium number")
#     else:
#         print(f"{num} is not disarium number")

# except ValueError:
#     print("Invalid input!")
     



# def is_desarium(number):
#     num_str = str(number)
#     digit_sum = 0
#     position = 1

#     for digit in num_str:
#         digit_sum += int(digit) ** position
#         position += 1

#     return digit_sum == number

# try:
#     num = input("Enter the number: ")

#     if is_desarium(num):
#         print(f"{num} this number is desarium number")
#     else:
#         print(f"{num} this number is not disarium number")

# except ValueError:
#     print("Entered number is not disarium number")



# def is_disarium_enumerate(number):
#     num_str = str(number)
#     digit_sum = sum(int(digit) ** (index + 1) for index, digit in enumerate(num_str))
#     return digit_sum == number

# def is_disarium_manual(number):
#     num_str = str(number)
#     digit_sum = 0
#     position = 1
#     for digit in num_str:
#         digit_sum += int(digit) ** position
#         position += 1
#     return digit_sum == number

# def disarium_in_range_enumerate(start, end):
#     print(f"\nDisarium numbers using enumerate from {start} to {end}:")
#     for num in range(start, end + 1):
#         if is_disarium_enumerate(num):
#             print(num, end=" ")
#     print()

# def disarium_in_range_manual(start, end):
#     print(f"\nDisarium numbers using manual logic from {start} to {end}:")
#     for num in range(start, end + 1):
#         if is_disarium_manual(num):
#             print(num, end=" ")
#     print()

# # Main execution
# try:
#     start = int(input("Enter start of range: "))
#     end = int(input("Enter end of range: "))

#     disarium_in_range_enumerate(start, end)
#     disarium_in_range_manual(start, end)

# except ValueError:
#     print("Invalid input! Please enter integers only.")



# def is_disarium(num):
#     num_str = str(num)
#     digit_sum = sum(int(digit) ** (index + 1) for index, digit in enumerate(num_str))
#     return num == digit_sum
# disarium_numbers = [num for num in range(1, 1001) if is_disarium(num)]

# print("Disarium numbers between 1 and 1001: ")

# for num in disarium_numbers:
#     print(num, end='|')


# def is_happy_number(num):
#     seen = set()
#     while num != 1 and not in seen:
#         seen.add(num)
#         num = sum(int(i) ** 2 for i in str(num))
#     return num == 1

# num = int(input("Enter a number: "))
# if is_happy_number(num):
#     print(f"{num} is a happy number")
# else:
#     print(f"{num} is not a HAppy number")

# def is_happy_number(num):
#     seen = set()
#     while num != 1 and num not in seen:
#         seen.add(num)
#         num = sum(int(i) ** 2 for i in str(num))
#     return num == 1

# happy_numbers = []

# for num in range(1, 101):
#     if is_happy_number(num):
#         happy_numbers.append(num)

# print("Happy Numbers between 1 and 100: ")
# print(happy_numbers)

# def is_happy_number(num):
#     seen = set()
#     while num != 1 and num not in seen:
#         seen.add(num)
#         num = sum(int(i) ** 2 for i in str(num))

#     return num == 1

# happy_numbers = []
# is_happy_numbers = []
# for num in range(1, 101):
#     if is_happy_number(num):
#         happy_numbers.append(num)

# print("Happy Numbers between 1 and 100: ")
# print(happy_numbers)


# def is_happy_numbers(num):
#     seen = set()

#     while num != 1 and num not in seen:
#          seen.add(num)
#          num = sum(int(i) ** 2 for i in str(num))

#     return num == 1

# happy_numbers = []

# for num in range(1, 1001):
#     if is_happy_number(num):
#         happy_numbers.append(num)

# print("Happy Numbers between 1 and 100: ")
# print(happy_numbers)      


# def is_happy_number(num):
#     seen = set()
#     while num != 1 and num not in seen:
#         seen.add(num)
#         num = sum(int(i) ** 2 for i in str(num))
#     return num == 1

# happy_numbers = []

# for num in range(1, 101):
#     if is_happy_number(num):
#         happy_numbers.append(num)

# print("Happy Numbers between 1 to 100")
# print(happy_numbers)

# def is_happy_numbers(num):
#     seen = set()
#     while num != 1 and num not in seen:
#         seen.add(num)
#         num = sum(int(i) ** 2 for i in str(num))

#     return num == 1

# happy_numbers = []

# for num in range(1, 18):
#     if is_happy_numbers(num):
#          happy_numbers.append(num)

# print("happy numbers between 1 and 100: ")
# print(happy_numbers)



# def is_harshad_number(num):
#     digit_sum = sum(int(i) for i in str(num))

#     return num % digit_sum == 0

# num = int(input("Enter a number: "))

# if is_harshad_number(num):
#     print(f"{num} is a harshad Number. ")
# else:
#     print(f"{num} is not harshad Number")



# def is_pronic_number(num):
#     for n in range(1, int(num ** 0.5) + 1):
#         if n * (n + 1) == num:
#             return True
#     return False

# print("Pronic numbers between 1 and 100 are: ")
# for i in range(1, 101):
#     if is_pronic_number(i):
#         print(i, end = "|")

# numbers = [10, 20, 30, 40, 50]

# sum_of_numbers = 0

# for i in numbers:
#     sum_of_numbers += i

# print("sum of elements in the list: ", sum_of_numbers)



# numbers = [10, 20, 30, 40, 50]

# product_of_numbers = 1

# for i in numbers:
#     product_of_numbers *= i

# print(f"Sum of elements: {product_of_numbers}")



# numbers = [30, 40, 30, -45, 50, 60]

# minimum = numbers[0]

# for i in numbers:
#     if i < minimum:
#         minimum = i
# print(minimum)

# numbers = [30, 10, 5, 20]
# numbers.sort(reverse=True)

# if len(numbers) >= 2:
#     second_largest = numbers[1]
#     print("The second largest number in the list is: ", second_largest)

# else:
#     print("The list does not contain a second largest number")


# def find_n_largest_element(lst, n):
#     sorted_list = sorted(lst, reverse=True)

#     largest_elements = sorted_list[:n]
#     return largest_elements

# numbers = [30, 10, 45, 5, 20, 15, 3, 345, 67, 54, 87, 98, 100, 34]

# try:
#     N = int(input("N = "))
#     result = find_n_largest_element(numbers, N)
#     print(f"The {N} largest elements in the list are: {result}")
# except ValueError:
#     print("Please enter a valid integer.")



# def find_n_largest_element(list, n):
#     sorted_list = sorted(list, reverse = True)

#     largest_elements = sorted_list[:n]
#     return largest_elements

# numbers = [30, 10, 45, 5, 20, 15, 3, 345, 67, 54, 87, 98, 100, 34]

# try:
#     N = int(input("N = "))
#     result = find_n_largest_element(numbers, N)
#     print(f"The{N}largest elements in the list are: {result}")

# except ValueError:
#     print("Please enter a valid integer. ")

# def find_n_largest_elements(list, n):
#     sorted_list = sorted(list, reverse = True)

#     largest_elements = sorted_list[:n]
#     return largest_elements
    
# numbers = [30, 10, 45, 5, 15, 345, 67, 54, 87, 98, 100, 34]

# try:
#     N = int(input("N ="))
#     result = find_n_largest_elements(numbers, N)

# except ValueError:
#     print("Please enter a valid integer. ")





# def even_number(num):
#     even = []
#     for n in range(num):
#         if n % 2 == 0:
#             even.append(n)
#     print(f"The even numbers are: {even}")

# num = int(input("enter the number: "))

# even_number(num)


# def find_words(words, k):
#     result = []

#     for i in words:
#         if len(i) > k:
#             result.append(i)
#     return result

# world_list = ["apple", "banana", "cherry", "date", "elderberry", "dragor"]

# k = 5

# long_words = find_words(world_list, k)

# print(f"Words longer than {k} characters: {long_words}")

# def categorize_words(words, k):
#     longer = []
#     shorter_or_equal = []

#     for word in words:
#         if len(word) > k:
#             longer.append(word)
#         else:
#             shorter_or_equal.append(word)

#     return longer, shorter_or_equal

# world_list = ["apple", "banana", "cherry", "date", "elderberry", "dragor", "jackfruit", "AKASKASAKSKSKSAKS"]

# k = 6
# longer_words, shorter_equal_words = categorize_words(world_list, k)

# print(f"words longer than {k}: {longer_words}")
# print(f"Words shorter or equal to {k}: {shorter_equal_words}")

# def categorize_words(words, k):
#     longer = []
#     shorter_or_equal = []

#     for word in words:
#         if len(word) > k:
#             longer.append(word)
#         else:
#             shorter_or_equal.append(word)
    
#     return longer, shorter_or_equal


# world_list = ["apple", "banana", "cherry", "date", "elderberry", "dragor", "jackfruit", "AKASKASAKSKSKSAKS"]

# k = 6
# longer_words, shorter_equal_words = categorize_words(world_list, k)

# print(f"words longer than {k}: {longer_words}")
# print(f"Words shorter or equal to {k}: {shorter_equal_words}")



# def remove_char(input_str, i):
#     if i < 0 or i >= len(input_str):
#         print(f"Invalid index {i}. The string remains unchanged. ")
#         return input_str
    
#     result_str = input_str[:i] + input_str[i + 1:]

#     return result_str

# input_str = "Hello,wWorld!"
# i = 7

# new_str = remove_char(input_str, i)
# print(f"Original string: {input_str}")
# print(f"String after removing {i}th character: {new_str}")

# def remove_char(input_str, i):
#     if i < 0 or i >= len(input_str):
#         print(f"Inavild index{i}. The string remains unchanged. ")
#     return input_str
    
#     result_str = input_str[:i] + input_str[i + 1:]

#     return result_str

# input_str = "Hello, wWorld!"
# i = 7

# new_str = remove_char(input_str, i)

# print(f"Original string: {input_str}")
# print(f"String after removing{i}th charcter : {new_str}")

# def remove_char(input_str, i):
#     if i < 0 or i >= len(input_str):
#         print(f"Invalid index{i}. The string rmains unchanged. ")
#     return input_str
    
#     result_str = input_str[:i] + input_str[i + 1:]

#     return result_str

# input_str = "Hello, wWorld!"
# i = 7

# new_str = remove_char(input_str, i)
# print(f"Original string: {input_str}")

# def remove_shar(input_str, i):
#     if i < 0 or i >= len(input_str):
#         print(f"Invalid index{i}. The string remains unchanged. ")
#     return input_str
    
#     result_str = input_str[:i] + input_str[i + 1:]

#     return result_str

# input_str = "Hello, wWorld!"
# i = 7

# new_str = remove_char(input_str, i) 
# print(f"Original string: {input_str}")


# input_str = "Python program to split and join a string"
# word_list = input_str.split()

# separator = " "
# output_str = separator.join(word_list)

# print("Original string: ", input_str)
# print("list of split words: ", word_list)
# print("Joined string: ", output_str)


# input_str = "Python program to split and join  string"

# world_list = input_str.split()

# separator = " "
# output_str = separator.join(world_list)

# print("Original string: ", input_str)
# print("List of split words: ", world_list)
# print("joined string:  ", output_str)



# def is_binary_str(input_str):
#     for i in input_str:
#         if i not in '01':
#             return False
#     return True

# input_str = "10010101010"

# if is_binary_str(input_str):
#     print(f"'{input_str}' is a binary string.")
# else:
#     print(f"'{input_str}' is not a binary string.")


# def is_binary_str(input_str):
#     for i in input_str:
#         if i not in '01':
#             return False
#     return True
# input_str = "10010101010"

# if is_binary_str(input_str):
#     print(f"'{input_str}' is a binary string.")
# else:
#     print(f"'{input_str}' is a binary string. ")

# def uncommon_words(str1, str2):
#     words1 = set(str1.split())
#     words2 = set(str2.split())

#     uncommon_words_set = words1.symmetric_difference(words2)
#     uncommon_words_list = list(uncommon_words_set)

#     return uncommon_words_list

# string1 = "This is the first string"
# string2 = "This is the second string"

# uncommon = uncommon_words(string1, string2)

# print("Uncommon words: ", uncommon)

# def uncommon_words(str1, str2):
#     words1 = set(str1.split())
#     words2 = set(str2.split())

#     uncommon_words_set = words1.symmetric_difference(words2)
#     uncommon_words_list = list(uncommon_words_set)

#     return uncommon_words_list

# strings1 = "This is the first string"

# string2 = "This is the second string"

# uncommon = uncommon_words(string1, string2)
# print("Uncommon words: ", uncommon)

# def find_duplicates(input_str):
#     char_count = {}
#     duplicates = []

#     for i in input_str:
#         if i in char_count:
#             char_count[i] += 1
#         else:
#             char_count[i] = 1

#     for i, count in char_count.items():
#         if count > 1:
#             duplicates.append(i)
#     return duplicates

# input_string = "piyush sharma"

# duplicate_chars = find_duplicates(input_string)

# print("Duplicates charcaters: ", duplicate_chars)

# def find_duplicates(input_str):
#     char_count = {}
#     duplicates = []

#     for i in input_str:
#         if i in char_count:
#             char_count[i] += 1
#         else:
#             char_count[i] = 1
    
#     for i, count in char_count.items():
#         if count > 1:
#             duplicates.append()
#     return duplicates

# input_string = "piyush sharma"

# duplicate_chars = find_duplicates(input_string)

# def find_duplicates(input_str):
#     char_count = {}
#     duplicates = []

#     for i in input_str:
#         if i in char_count:
#             char_count[i] += 1
#         else:
#             char_count[i] = 1

#     for i, count in char_count.items():
#         if count > 1:
#             duplicates.append()
#     return duplicates


# def find_duplicates(input_str):
#     char_count = {}
#     duplicates = []

#     for i in input_str:
#         if i in char_count:
#             char_count += 1
#         else:
#             char_count = 1

#     for i, count in char_count:
#         if count > 1:
#             duplicates.append()
#     return duplicates

# input_string = 'piyush sharma'

# duplicate_chars = find_duplicates(input_string)

# print("Duplicates charcaters: ", duplicate_chars)


# def find_duplicates(input_str):
#     char_count = {}

#     duplicates = []

#     for i in input_str:
#         if i in char_count:
#             char_count += 1
#         else:
#             char_count = 1

#     for i, count in char_count:
#         if char_count > 1:
#             duplicates.append()
#     return duplicates

# input_string = "Piyush sharma"

# duplicates_chars = find_duplicates(input_string)

# print("Duplicates charcters: ", duplicates_chars)

# def find_duplicates(input_str):
#     char_count = {}

#     duplicates = []

#     for i in input_str:
#         if i in char_count:
#             char_count[i] += 1
#         else:
#             char_count[i] = 1

#     for i, count in char_count.items():
#         if count > 1:
#             duplicates.append(i)

#     return duplicates

# input_string = "piyush sharma"

# duplicates_char = find_duplicates(input_string)

# print("Duplicate characters: ", duplicates_char)


# def find_duplicates(input_str):
#     char_count = {}

#     duplicates = []

#     for i in input_str:
#         if i in char_count:
#             char_count[i] += 1
#         else:
#             char_count[i] = 1

#     for i, count in char_count.items():
#         if count > 1:
#             duplicates.append(i)
    
#     return duplicates

# input_string = "piyush sharma"

# duplicates_char = find_duplicates(input_string)

# print("Duplicate characters: ", duplicates_char)


# def find_duplicates(input_str):
#     char_count = {}
#     duplicates = []

#     for i in input_str:
#         if i in char_count:
#             char_count[i] += 1
#         else:
#             char_count[i] = 1

#     for i, count in char_count.items():
#         if count > 1:
#             duplicates.append(i)
    
#     return duplicates

# input_string = "Akash Nagappagol"

# duplicates_chars = find_duplicates(input_string)

# print("Duplicates characters: ", duplicates_chars)

# def find_duplicates(input_str):
#     char_count = {}
#     duplicates = []

#     for i in input_str:
#         if i in char_count:
#             char_count[i] += 1
#         else:
#             char_count[i] = 1

#     for i, count in char_count.items():
#         if count > 1:
#             duplicates.append(i)
    
#     return duplicates

# input_string = "Akash Nagappagol"

# duplicate_chars = find_duplicates(input_string)

# print("duplicate charcters: ", duplicate_chars)

# import re
# def check_special_char(in_str):
#     pattern = r''

#     if re.search(pattern, in_str):
#         return True
#     else:
#         return False

# input_string = str(input("Enter a string: "))

# contains_special = check_special_char(input_string)

# if contains_special:
#     print("The string contains special characters.")

# else:
#     print("The string does not contain special characters. ")

# import re

# def check_special_char(in_str):
#     pattern = r''

#     if re.search(pattern, in_str):
#         return True
#     else:
#         return False
    
# input_string = str(input("Enter a string: "))

# contains_special = check_special_char(input_string)

# if contains_special:
#     print("The string contains special charcters.")
# else:
#     print("The string does not contain special charcters.")

# import re

# def check_special_char(in_str):
#     pattern = r''

#     if re.search(pattern, in_str):
#         return True
#     else:
#         return False
    
# input_string = str(input("Enter a string: "))

# contains_special = check_special_char(input_string)

# if contains_special:
#     print("The string contains special characters.")
# else:
#     print("The string does not contain special charcters.")


# def check_special_char(in_str):
#     pattern = r''

#     if re.search(pattern, in_str):
#         return True
#     else:
#         return False

# input_string = str(input("Enter a string: "))

# contains_special = check_special_char(input_string)

# if contains_special:
#     print("The string contains special characters.")
# else:
#     print("The string does not contain special characters. ")

# import re

# def check_special_char(in_str):
#     pattern = r'[!@#$%^&*()_+{}\]'

#     if re.search(pattern, in_str):
#         return True
#     else:
#         return False
    

# input_string = str(input("Enter a string: "))

# contains_special = check_special_char(input_string)

# if contains_special:
#     print("The string contains special characters. ")
# else:
#     print("The string does not contain special charcters. ")



# my_dict = {
#     'a': 10,
#     'b': 20,
#     'c': 10,
#     'd': 30,
#     'e': 20
# }



# uni_val = set()

# for i in my_dict.values():
#     uni_val.add(i)

# unique_value_list = list(uni_val)

# print("Unique values in the dictionary: ", unique_value_list)


# def check_special_char(in_str):
#     pattern = r''

#     if re.search(pattern, in_str):
#         return True
#     else:
#         return False

# input_string = str(input("Enter a string: "))

# contains_special = check_special_char(input_string)

# if contains_special
#    print("The string contains special characters. ")
# else:
#     print("The string not contain special characters.")


# def check_special_char(in_str):
#     pattern = r''

#     if re.search(pattern, in_str):
#         return True
#     else:
#         return False
    
# input_string = str(input("Enter a string: "))

# contains_special = check_special_char(input_string)

# if contains_special:
#     print("The string contains special characters: ")
# else:
#     print("The string does not contain special characters.")


# my_dict = {
#     'a': 10,
#     'b': 20,
#     'c': 30,
#     'd': 40,
#     'e': 50
# }

# total_sum = 0

# for i in my_dict.values():
#     total_sum += i

# print("Sum of all items in the dicitionary:", total_sum)



# dict1 = {'a': 1, 'b': 2}
# dict2 = {'c': 3, 'd': 4}

# dict1.update(dict2)

# print("Merged Dictionary(using update()):", dict1)


# dict1 = {'a': 1, 'b': 2}
# dict2 = {'c': 3, 'd': 4}

# dict1.update(dict2)

# print("Merged Dictionary(using update()):", dict1)



# dict1 = {'a': 1, 'b': 2}
# dict2 = {'c': 3, 'd': 4}

# merged_dict = {**dict1, **dict2}

# print("Merged Dictionary(uring dictionary unpacking):", merged_dict)


# dict1 = {'a': 1, 'b': 2}
# dict2 = {'c': 3, 'd': 4}


# merged_dict = {**dict1, **dict2}

# print("Merged Dictionary (using dictionary unpacking):", merged_dict)


# key_values_list = [('a', 1), ('b', 2), ('c', 3), ('d', 4)]

# flat_dict = {}
# for key, value in key_values_list:
#     print("Flat dictionary:", flat_dict)


key_values_list = [('a', 1), ('b', 2), ('c', 3), ('d', 4)]

# flat_dict = {}

# for key, value in key_values_list:
#     flat_dict[key] = value

# print("Flat Dictionary: ", flat_dict)


# flat_dict = {}

# for key, value in key_values_list:
#     flat_dict[key] = value

# print("updated orderedict:", flat_dict)
# flat_dict = {}

# for key, value in key_values_list:
#     flat_dict[key] = value

# print()


# from collections import OrderedDict

# ordered_dict = OrderedDict([('b', 2), ('b', 3), ('d', 4)])

# new_item = ('a', 1)
# new_ordered_dict = OrderedDict([new_item])

# #new_ordered_dict = orderedDict([new_item])

# print("Update OderedDict: ", new_ordered_dict)


# from collections import OrderedDict

# def check_order(string, reference):
#     string_dict = OrderedDict.fromkeys(string)
#     reference_dict = OrderedDict.fromkeys(reference)

#     return string_dict == reference_dict

# input_string = "hello world"
# reference_string = "helo wrd"

# if check_order(input_string, reference_string):
#     print("The order of characters in the input string matches the refference")
# else:
#     print("The order of characters in the input string does not match the reference")



# from collections import OrderedDict

# def check_order(string, reference):
#     string_dict = OrderedDict.fromkeys(string)
#     reference_dict = OrderedDict.fromkeys(reference)

#     return string_dict == reference_dict

# input_string = "hello world"

# refernce_string = "helo wrd"

# if check_order(input_string, refernce_string):
#     print("")
# else:
#     print("")




# def check_order(string, reference):
#     string_dict = OrderedDict.fromkeys(string)
#     reference_dict = OrderedDict.fromkeys(reference)

#     return string_dict == reference_dict

# input_string = "hello world"
# reference_string = "helo wrd"

# if check_order(input_string, reference_string):
#     print("The order of charcters in the input string matches the reference")
# else:
#     print("The order of charcters in the input string does not match")
    




# from collections import OrderedDict

# def check_order(string, reference):
#     string_dict = OrderedDict.fromkeys(string)
#     reference_dict = OrderedDict.fromkeys(reference)

#     return string_dict == reference_dict

# input_string = "hello world"
# reference_string = "helo wrd"

# if check_order(input_string, reference_string):
#     print("The order of characters in the input string matches the refernce")
# else:
#     print("The order of characters in the input string does not match")



# from collections import OrderedDict

# def check_order(string, refernce):
#     string_dict = OrderedDict.fromkeys(string)
#     reference_dict = OrderedDict.fromkeys(string)

#     return string_dict == reference_dict

# input_string = "hello world"
# reference_string = "helo wrd"

# if check_order(input_string, reference_string):
#     print("The order of charcters in the input string matches the reference ")

# else:
#     print("The order of characters in the input string does not match ")


# def check_order(string, reference):
#     string_dict = OrderedDict.fromkeys(string)
#     reference_dict = OrderedDict.fromkeys(reference)

#     return string_dict == reference_dict

# input_string = "hello world"
# reference_string = "helo wrd"

# if check_order(input_string, reference_string):
#     print("The order of characters in the input string matches the reference")

# else:
#     print("The order of characters in the input string does not match the ")


# sample_dict = {'apple': 3, 'banana': 1, 'cherry': 2, 'date': 4}

# sorted_dict_by_keys = dict(sorted(sample_dict.items()))

# print("sorted by keys:")
# for key, value in sorted_dict_by_keys.items():
#     print(f"{key}: {value}")



# sample_dict = {'apple': 3, 'banana': 1, 'cherry': 2, 'date': 4}

# sorted_dict_by_keys = dict(sorted(sample_dict.items()))

# print("sorted by keys: ")

# for key, value in sorted_dict_by_keys.items():
#     print(f"{key}: {value}")


# sample_dict = {'apple': 3, 'banana': 1, 'cherry': 2, 'date': 4}

# sorted_dict_by_keys = dict(sorted(sample_dict.items()))

# print("sorted by keys: ")

# for key, value in sorted_dict_by_keys.items():
#     print(f{keys}: {values})


# sample_dict = {'apple': 3, 'banana': 1, 'cherry': 2, 'date': 4}

# sorted_dict_by_keys = dict(sorted(sample_dict.items()))

# print("Sorted by keys: ")
# for key, value in sorted_dict_by_keys.items():
#     print(f"{key}: {value}")


# sample_dict = {'apple': 3, 'banana': 1, 'cherry': 2, 'date': 4}

# sorted_dict_by_keys = dict(sorted(sample_dict.items()))

# print("sorted by keys: ")


# sample_dict = {'apple': 3, 'banana': 1, 'cherry': 2, 'date': 4}

# sorted_dict_by_keys = dict(sorted(sample_dict.items()))

# print("sorted by keys: ")
# for key, value in sorted_dict_by_keys.items():
#     print(f"{key}: {value}")

# sample_dict = {'apple': 3, 'banana': 1, 'cherry': 2, 'date': 4}

# sorted_dict_by_keys = dict(sorted(sample_dict.items()))

# print("Sorted by keys: ")

# for key, value in sorted_dict_by_keys.items():
#     print(f"{key}: {value}")

# 


# import math

# C = 50
# H = 30

# def calculate_Q(D):
#     return int(math.sqrt((2 * C * D) / H))

# input_sequence = input("Enter common-separated values of D: ")
# D_values = input_sequence.split(',')

# result = [calculate_Q(int (D)) for D in D_values]
# print(','.joint(map(str, result)))


# import math

# C = 50
# H = 30

# def calculate_Q(D):
#     return int(math.sqrt((2 * C * D) / H))

# input_sequence = input("Enter comma-separated values of D: ")
# D_values = input_sequence.split(',')
# result = [calculate_Q(int(D)) for D in D_values]
# print(','.join(map(str, result)))



# import math
# C = 50
# H = 30

# def calculate_Q(D):
#     return int(math.sqrt((2 * C * D)/H))
# input_sequence = input("Enter comma-separated values of D: ")
# D_values = input_sequence.split(',')

# result = [calculate_Q(int(D)) for D in D_values]
# print(','.join(map(str, result)))

# import math
# C = 50
# H = 30
# def calculate_Q(D):
#     return int(math.sqrt((2 * C * D)/H))
# input_sequence = input("Enter comma-separated values of D: ")
# D_values = input_sequence.split(',')

# result = [calculate_Q(int(D)) for D in D_values]
# print(','.join(map(str, result)))



# import math

# C = 50
# H = 30

# def calculate_Q(D):
#     return int(math.sqrt((2 * C * D) / H) )

# input_sequence = input("Enter comma-separated values of D: ")
# D_values = input_sequence.split(',')

# result = [calculate_Q(int(D)) for D in D_values]
# print(','.join(map(str, result)))


# import math
# C = 50
# H = 30

# def calculate_Q(D):
#     return int(math.sqrt((2 * C * D) / H))

# input_sequence = input("ENter comma-separated values of D: ")
# D_values = input_sequence.split(',')

# result = [calculate_Q(int(D)) for D in D_values]
# print(','.join(map(str, result)))


# import math

# C = 50
# H = 30

# def calculate_Q(D):
#     return int(math.sqrt((2 * C * D) / H))

# input_sequence = input("Enter comma-separated values of D: ")
# D_values = input_sequence.split(',')

# result = [calculate_Q(int(D)) for D in D_values]
# print(','.join(map(str, result)))


# import math

# C = 50
# H = 30

# def calculate_Q(D):
#     return int(math.sqrt((2 * C * D) / H))

# input_sequence = input("Enter comma-separated values of D: ")
# D_values = input_sequence.split(',')

# result = [calculate_Q(int(D)) for D in D_values]
# print(','.join(map(str, result)))


# import math

# C = 50
# H = 30

# def calculate_Q(D):
#     return int(math.sqrt((2 * C * D) / H))

# input_sequence = input("Enter comma-separated values of D: ")
# D_values = input_sequence.split(',')

# result = [calculate_Q(int(D)) for D in D_values]
# print(','.join(map(str, result)))

# import math

# C = 50
# H = 30

# def calculate_Q(D):
#     return int(math.sqrt((2 * C * D) / H))

# input_sequence = input("Enter comma-separated values of D: ")
# D_values = input_sequence.split(',')

# result = [calculate_Q(int(D)) for D in D_values]
# print(','.join(map(str, result)))



# X, Y = map(int, input("Enter two digits (X, Y): ").split(','))

# array = [[0 for j in range(Y) for i in range(X)]]

# for i in range(X):
#     for j in range(Y):
#         array[i][j] = i * j

# for row in array:
#     print(row)

# X, Y = map(int, input("Enter two digits(X, Y): ").split(','))

# array = [[0 for j in range(Y)] for i in range(X)]

# for i in range(X):
#     for j in (Y):
#         array[i][j] = i * j

# for row in array:
#     print(row)


# X, Y = map(int, input("Enter two digits (X, Y): ").split(','))

# array = [[0 for j in range(Y)] for i in range(X)]

# for i in range(X):
#     for j in range(Y):
#         array[i][j] = i * j

# for row in array
#     print(row)


# X, Y = map(int, input("Enter two digits (X, Y): ").split(','))

# array = [[0 for j in range(Y)] for i in range(X)]

# for i in range(X):
#     for j in range(Y):
#         array[i][j] = i * j


# X, Y = map(int, input(int, input("Enter two digits(X, Y): ").split(',')))

# array = [[0 for j in range(Y)]for i in range(X)]

# for i in range(X):
#     for j in range(Y):
#         array[i][j] = i * j 

# for row in array:
#     print(row)

          
# X, Y = map(int, input("Enter two digits (X, Y): ").split(','))

# array = [[0 for j in range(Y)] for i in range(X)]

# for i in range(X):
#     for j in range(Y):
#         array[i][j] = i * j

# for row in array:
#     print(row)

# X, Y = map(int, input("Enter two digits(X, Y): ").split(','))
# array = [[0 for j in range(Y)] for i in range(X)]

# for i in range(X):
#     for j in range(Y):
#         array[i][j] = i * j

# for row in array:
#     print(row)


# input_sequence = input("Enter a comma-separated sequence of words: ")

# words = input_sequence.split(',')
# sorted_words = sorted(words)
# sorted_sequence =','.join(sorted_words)
# print("Sorted words:", sorted_sequence)


# input_sequence = input("Enter a sequence of whitespace-separated words: ")
# words = set(input_sequence.split())
# sorted_words = sorted(words)

# result = ' '.join(sorted_words)
# print("Result: ", result)

# input_sequence = input("Enter a comma-separated sequence of words:")
# words = input_sequence.split(',')
# sorted_words = sorted(words)
# sorted_sequence = ','.join(sorted_words)
# print("Sorted words: ", sorted_sequence)

# input_sequence = input("Enter a sequence of whitespace-separated words:")
# words = set(input_sequence.split())
# sorted_words = sorted(words)
# result = ' '.join(sorted_words)
# print("Result:", result)

# sentence = input("Enter a sentence: ")

# letter_count = 0
# digit_count = 0

# for char in sentence:
#     if char.isalpha():
#         letter_count += 1
#     elif char.isdigit():
#         digit_count += 1

# print("LETTERS", letter_count)
# print("DIGITS", digit_count)


# import re

# def is_valid_password(password):
#     if 6 <= len(password) <= 12:
#         if re.match(r"^(?=.*[a-z])(?=.*[A-Z])(?=.*[0-9])(?=.*[$#@])", password):
#             return True
#         return False
    
# passwords = input("Enter passwords separated by commas: ").split(',')
# valid_passwords = []

# for psw in passwords:
#     if is_valid_password(psw):
#         valid_passwords.append(psw)

# # print(','.join(valid_passwords))
# import re
# def is_valid_password(password):
#     if 6 <= len(password) <= 12:
#         if re.match()
#            return True
#     return False

# passwords = input('Enter passwords separated by commas: ').split(',')
# valid_passwords = []

# for psw in passwords:
#     if is_valid_password(psw):
#         valid_passwords.append(psw)

# print(','.join(valid_passwords))


# class DivisibleBySeven:
#     def __init__(self, n):
#         self.n = n

#     def generate_divisible_by_seven(self):
#         for num in range(self.n + 1):
#             if num%7 == 0:
#                 yield num

# n = int(input("Enter your desired range: "))

# divisible_by_seven_generator = DivisibleBySeven(n).generate_divisible_by_seven

# for num in divisible_by_seven_generator:
#     print(num)

# class Divisiblebyseven:
#     def __init__(self, n): 
#         self.n = n

#     def generate_divisible_by_seven(self):
#         for num in range(self.n + 1):
#                 if num%7 == 0: 
#                     yield num

# n = int(input("Enter your desired range: "))

# divisible_by_seven_generator = DivisibleBySeven(n).generate_divisible_by_seven

# for num in divisible_by_seven_generator:
#     print(num)



# input_sentence = input("Enter a sentence: ")

# words = input_sentence.split()

# word_freq = {}

# for word in words:
#     word = word.strip('.,?')
#     word = word.lower()
#     if word in word_freq:
#         word_freq[word] += 1
#     else:
#         word_freq[word] = 1

# sorted_words = sorted(word_freq.items())

# for word, frequency in sorted_words:
#     print(f"{word}:{frequency}")



# input_sentence = input("Enter a sentence: ")

# words = input_sentence.split()

# word_freq = {}

# for word in words:
#     word = word.strip('.,?')

#     word = word.lower()

#     if word in word_freq:
#         word_freq[word] += 1
    
#     else:
#         word_freq[word] = 1

# sorted_words = sorted(word_freq.items())

# for word, frequency in sorted_words:
#     print(f"{word}:{frequency}")


# input_sentence = input("Enter a sentence: ")

# words = input_sentence.split()

# word_freq = {}

# for word in words:
#     word = word.strip('.,?')
#     word = word.lower()
#     if word in word_freq:
#         word_freq[word] += 1
#     else:
#         word_freq[word] = 1

# sorted_words = sorted(word_freq.items())

# for word, frequency in sorted_words:
#     print(f"{word}:{frequency}")
    
# class Person:
#     def getGender(self):
#         return "Unknown"

# class Male(Person):
#     def getGender(self):
#         return "Male"

# class Female(Person):
#     def getGender(self):
#     return "Female"

# person = Person()
# male = Male()
# female = Female()

# print(person.getGender())
# print(male.getGender())
# print(female.getGender())


# subjects = ["I", "You"]
# verb = ["Play", "Love"]
# objects = ["Hockey", "Football"]

# sentences = []

# for sub in subjects:
#     for vrb in verb:
#         for obj in objects:
#             sentence = f"{sub} {vrb} {obj}."
#             sentences.append(sentence)

# for sentence in sentences:
#     print(sentence)

# subjects = ["I", "You"]
# verbs = ["Play", "Love"]
# objects = ["Hockey", "Football"]

# sentences = []

# for sub in subjects:
#     for vrb in verbs:
#         for obj in objects:
#             sentence = f"{sub} {vrb} {obj}"
#             sentences.append(sentence)


# for sentence in sentences:
#     print(sentence)


# import zlib

# string = "hello world!hello world!hello world!hello world!"

# compressed_string = zlib.compress(string.encode())
# decompressed_string = zlib.decompress(compressed_string).decode()

# print("Original string: ", string)
# print("Compressed String: ", compressed_string)
# print("Decompressed String: ", decompressed_string)

# def binary_search(arr, target):
#     left, right = 0, len(arr) - 1

#     while left <= right:
#         mid = (left + right) // 2

#         if arr[mid] == target:
#             return mid
#         elif arr[mid] < target:
#             left = mid + 1
#         else:
#             right = mid - 1

#     return - 1


# sorted_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# target_element = 4
# result = binary_search(sorted_list, target_element)

# if result != -1:
#     print(f"Element {target_element} found at index {result}")
# else:
#     print(f"Element {target_element} not found in the list")



# def binary_search(arr, target):
#     left, right = 0, len(arr) - 1

#     while left <= right:
#         mid = (left + right) // 2

#         if arr[mid] == target:
#             return mid 
#         elif arr[mid] < target:
#             left = mid + 1
#         else:
#             right = mid - 1
    
#     return -1

# sorted_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]

# target_element = 4

# result = binary_search(sorted_list, target_element)

# if result != 1:
#     print(f"Elment {target_element} found at index {result}")
# else:
#     print(f"Element {target_element} not found in the list")



# def divisible_by_5_and_7(n):
#     for num in range(n + 1):
#         if num % 5 == 0 and num % 7 == 0:
#             yield num

# try:
#     n = int(input("Enter a value for n: "))
#     result = divisible_by_5_and_7(n)
#     print(','.join(map(str, result)))
# except ValueError:
#     print("Invalid input. Please enter a valid integer for n.")


# def divisible_by_5_and_7(n):
#     for num in range(n + 1):
#         if num % 5 == 0 and num % 7 == 0:
#             yield num


# try:
#     n = int(input("Enter a value for n: "))
#     result = divisible_by_5_and_7(n)
#     print(','.join(map(str, result)))
# except ValueError:
#     print("Invalid input. Please enter a valid integer for n.")


# def even_numbers(n):
#     for num in range(n + 1):
#         if num % 2 == 0:
#             yield num

# try:
#     n = int(input("Enter a value for n: "))
#     result = even_numbers(n)
#     print(','.join(map(str, result)))
# except ValueError:
#     print("Invalid input. Please enter a valid integer for n. ")


# def even_numbers(n):
#     for num in range(n + 1):
#         if num % 2 == 0:
#             yield num

# try:
#     n = int(input("Enter a value for n: "))
#     result = even_numbers(n)
#     print(','.join(map(str, result)))
# except ValueError:
#     print("Inavlid input. Pelase enter a valid integer for n.")


# def gcd(m, n):
#     cf = []
#     for i in range(1, min(m, n) + 1):
#         if (m%i) == 0 and (n%i) == 0:
#             cf.append(i)
#     return(cf[-i])


# def gcd(m, n):
#     cf = []
#     for i in range(1, min(m, n) + 1):
#         if (m % i) == 0 and (n % i) == 0:
#             cf.append(i)
#     return(cf[-1])


# def gcd(m, n):
#     cf = []
#     for i in range(1, min(m,n) + 1):
#         if (m % i) == 0 and (n % i) == 0:
#             cf.append(i)
#     return(cf[-1])

# def gcd(m, n):
#     cf = []
#     for i in range(1,min(m, n) + 1):
#         if (m % i) == 0 and (n % i) == 0:
#             cf.append(i)
#     return(cf[-1])


# def gcd(m, n):
#     for i in range(1, min(m, n) + 1):
#         if (m % i) == 0 and (n % i) == 0:
#             mrcf = i
#         return(mrcf)
    
# def factor(n):
#     f1 = []
#     for i in range(1, n+1):
#         if (n%i) == 0:
#             f1.append(i)
#     return(f1)

# def prime(n):
#     return(factor(n) == [1, n])

# def primesupto(m):
#     pl = []
#     for i in range(1, m+1):
#         if prime(i):
#             pl.append(i)
#     return(pl)

# def firstprimes(m):
#     (count, i, pl) = (0, 1, [])
#     while (count < m):
#         if prime(i):
#             (count, pl) = (count + 1,pl+[i])
#         i = i + 1
#     return(pl)

# def firstprimes(m):
#     (count, i, pl) = (0, 1, [])
#     while (count < m):
#         if prime(i):
#             (count.pl) = (count + 1, pl + [i])
#         i = i + 1
#     return (pl)

# def firstprimes(m):
#     (count, i, pl) = (0, 1, [])
#     while (count < m):
#         if prime(i):
#             (count, pl) = (count + 1, pl + [i])
#         i = i + 1
#     return(pl)

# def firstprimes(m):
#     (count, i, pl) = (0, 1, [])
#     while (count < m):
#         if prime(i):
#             (count, pl) = (count + 1, pl + [i])
#         i = i + 1
#     return(pl)

# def prime(n):
#     result =  True
#     for i in range(2, n):
#         if (n % i) == 0:
#             result = False
#         return(result)



# def prime(n):
#     result = True
#     for i in range(2, n):
#         if (n % i) == 0:
#             result = False
#         break
#     return(result)

# def prime(n):
#     (result, i) = (True, 2)
#     while (result and (i < n)):
#         if (n % i) == 0:
#             result = False
#         i = i + 1
#     return(result)

# import math
# def prime(n):
#     (result, i) = (True, 2)
#     while (result and (i < math.sqrt(n))):
#        if (n % i) == 0:
#            result = False
#        i = i + 1
#     return(result)

# def prime(n):
#     result = True
#     for i in range(2, n):
#         if ( n % i) == 0:
#             result = False
#         break
#     return (result)

# def  prime(n):
#     (result, i) = (True, 2)
#     while (result and (i < n)):
#         if ( n % i) == 0:
#             result = False
#         i = i + 1
#     return(result)

# import math
# def prime(n):
#     (result, i) = (True, 2)
#     while (result and (i < math.sqrt(n))):
#         if (n % i) == 0:
#             result = False
#         i = i + 1
#     return(result)

# import math
# def prime(n):
#     (result, i) = (True, 2)
#     while (result and (i < math.sqrt(n))):
#         if (n % i) == 0:
#             result = False
#         i = i + 1
#     return(result)


        
# import math
# def prime(n):
#     (result, i) = (True, 2)
#     while (result and (i < math.sqrt(n))):
#         if (n % i) == 0:
#             result = False
#         i = i + 1
#     return(result)

# def prime(n):
#     (result, i) = (True, 2)
#     while (result and (i < math.sqrt(n))):
#         if (n % i) == 0:
#             result = False
#         i = i + 1
#     return(result)


# def prime(n):
#     result = True
#     for i in range(2, n):
#         if (n % i) == 0:
#             result = False
#     return(result)

# def prime(n):
#     result = True
#     for i in range(2, n):
#         while(result and (i < n)):
#             if (n % i) == 0:
#                 result = False
#             i = i + 1
#         return(result)
    
# import math
# def prime(n):
#     (result, i) = (True, 2)
#     while ( result and (i < math.sqrt(n))):
#         if (n % i) == 0:
#              result = False
#         i = i + 1
#     return(result)

#There are infinetly primes
#How are they distributed
#Twin primes: p, p + 2
#Twin prime conjecture
#There are infinitely many twin primes
#Compute the differences between primes
#Use a dictionary
#Start checking from 3, since 2 is the smallest prime

# def factor(n):
#     f1 = []
#     for i in range(1, n+1):
#         if (n%i) == 0:
#             f1.append(i)
#     return(f1)

# def prime(n):
#     return(factor(n) == [1, n])

# def primediffs(n):
#     lastprime = 2
#     pd = {}

#     for i in range(3, n + 1):
#         if prime(i):
#             d = i - lastprime
#             lastprime = i
#             if d is pd.keys():
#                 pd[d] = pd[d] + 1
#             else:
#                 pd[d] = 1
#     return(pd)


# def primediffs(n):
#     lastprime = 2
#     pd = {}

#     for i in range(3, n + 1):
#         if prime(i):
#             d = i - lastprime
#             lastprime = i
#             if d is pd.keys():
#                 pd[d] = pd[d] + 1
#             else:
#                 pd[d] = 1

#     return(pd)

# def primeiffs(n):
#     lastprime = 2
#     pd = {}

#     for i in range(3, n + 1):
#         if prime(i):
#             d = i - lastprime
#             lastprime = i
#             if d is pd.keys():
#                 pd[d] = pd[d] + 1
#             else:
#                 pd[d] = 1
#     return(pd)

# def primeiffs(n):
#     lastprime = 2
#     pd = {}
#     for i in range(3, n + 1):
#         if prime(i):
#             d = i - lastprime
#             lastprime = i
#             if d is pd.keys():
#                 pd[d] = pd[d] + 1
#             else:
#                 pd[d] = 1
#     return(pd)

# def primeiffs(n):
#     lastprime = 2
#     pd = {}
#     for i in range(3, n + 1):
#         if prime(i):
#             d = i - lastprime
#             lastprime = i
#             if d is pd.keys():
#                 pd[d] = pd[d] + 1
#             else:
#                 pd[d] = 1
#     return(pd)

# def primeiffs(n):
#     lastprime = 2
#     pd = {}
#     for i in range(3, n + 1):
#         if prime(i):
#             d = i - lastprime
#             lastprime = i
#             if d is pd.keys():
#                 pd[d] = pd[d] + 1
#             else:
#                 pd[d] = 1
#     return(pd)            

      


# def primeiffs(n):
#     lastprime = 2
#     pd = {}
#     for i in range(3, n + 1):
#         if prime(i):
#             d = i - lastprime
#             lastprime = i
#             if d is pd.keys():
#                 pd[d] = pd[d] + 1
#             else:
#                 pd[d] = 1
#     return(pd)

# def primeiffs(n):
#     lastprime = 2
#     pd = {}
#     for i in range(3, n + 1):
#         if prime(i):
#             d = i - lastprime
#             lastprime = i
#             if d is pd.keys():
#                 pd[d] = pd[d] + 1
#             else:
#                 pd[d] = 1
#     return(pd)

# def gcd(m, n):
#     cf = [] #list for common factors
#     for i in range(1, min(m, n) + 1):
#         if (m % i) == 0 and (n % i) == 0:
#             cf.append(i)

#     return(cf[-1])

# def gcd(m, n):
#     for i in range(1, min(m, n) + 1):
#         if (m % i) == 0 and (n % i) == 0:
#             mrcf = i
#     return(mrcf)

# def gcd(m, n):
#     for i in range(1, min(m, n) + 1):
#         if (m % i) == 0 and (n % i) == 0:
#             mrcf = i
#     return(mrcf)


# def gcd(m, n):
#     (a, b) = (max(m, n), min(m, n))
#     if a % b == 0:
#         return(b)
#     else:
#         return(gcd(b, a - b))
    
#Euclid algorithm
#suppose n does not divide m
#then m = qn + r
#suppose d divides both m and n
#Then m = ad, n = bd
#m = qn + r ad = q(bd) + r
# r must be of the form cd
#if n divides m, gcd(m, n) = n
#Otherwise, compute gcd(n, m mod n)

# def gcd(m, n):
#     (a, b) = (max(m, n), min(m, n))
#     if a%b == 0:
#         return(b)
#     else:
#         return(gcd(b, a % b))
    
#Exception handling
# def gcd(m, n):
#     (a, b) = (max(m, n), min(m, n))
#     if a % b == 0:
#         return(b)
#     else:
#         return(gcd(b, a % b))

scores = ("shefali":[3, 22], "Haramanpreet":[200, 3]))

# if b  in scores.keys():
#     scores[b].append(s)
# else:
#     scores[b] = [s]

# try:
#     scores[b].append(s)
# except keyError:
#     scores = [s]


# if b in scores.keys():
#     scores[b].append(s)
# else:
#     scores[b] = [s]

# try:
#     scores[b].append(s)
# except keyError:
#     scores = [s]
# b = ("Akash":[2, 3])

# if b in scores.keys():
#     scores[b].append(scores)
# else:
#     scores[b] = [scores]

# try:
#     scores[b].append(scores)
# except KeyError:
#     scores = [scores]

# if b in scores.keys():
#     scores[b].append(scores)
# else:
#     scores[b] = [scores]

# try:
#     scores[b].append(scores)
# except KeyError:
#     scores = [scores]

# if b in scores.keys():
#     scores[b].append(scores)
# else:
#     scores[b] = [scores]

# try: 
#     scores[b].append(scores)
# except KeyError:
#     scores = [scores]

# if b in scores.keys():
#     scores[b].append(scores)
# else:
#     scores[b] = [scores]

# try:
#     scores[b].append(scores)
# except KeyError:
#     scores[b] = [scores]

# if b in scores.keys():
#     scores[b].append(scores)
# else:
#     scores[b] = [scores]

# try:
#     scores[b].append(scores)
# except KeyError:
#     scores[b] = [scores]

#Classes and objects

#Abstract datatype
#Stores some information
#Designed functions to manipulate the information
#For instance, stack: last_in, first-out
#push(), pop()
#Separate the(private) implementation from the (public) specification
#class
#Remplate for a datatype
#How data is stored
#How public functins manipulate data
#object
#concrete instance of template

class Point:
    def __init(self, a = 0, b = 0):
        self.x = a
        self.y = b
    
    def translate(self, deltax, delatay):
        self.x += deltax
        self.y += delatay
    
    def odistance(self):
        import math
        d = math.sqrt(self.x*self.x + self.y*self.y)
        return(d)


# class Point:
#     def __init(self, a = 0, b = 0):
#         self.x = a
#         self.y = b
    
#     def translate(self, deltax, delatay):
#         self.x += deltax
#         self.y += delatay
    
#     def odistance(self):
#         import math
#         d = math.sqrt(self.X*self.x + self.y * self.y)
#         return(d)
    

#(r, 0) instead of (x, y)
# r = sqrt(x**2, y**2)
# 0 = tan(y/x)

import math
class Point:
    def __init__(self, a = 0, b = 0):
        self.r = math.sqrt(a * a + b * b)
        if a == 0:
            self.theta = math.pi/2
        else:
            self.theta = math.atan(b / a)


#Translation
#Convert(r, 0) to (x, y)
# x = r cos0, y = r sin0
#recompute r, 0 from
#(x + delta(x), y + delta(y))

# def trnaslate(self, deltax, detay):
#     x = self.r * math.cos(self.theta)
#     y = self.r * math.sin(self.theta)
#     x += deltax
#     y += detay
#     self.r = math.sqrt(x * x + y * y)
#     if x == 0:
#         self.theta = math.pi/2
#     else:
#         self.theta = math.atan(y/x)


#__init__() - constructor

#__str__() - convert object to string
#str(o) == o.__str()__
#implicitly invoked by print()
#__add__()
#implictly invoked by +
#similarly
#__mult__() invoked by +
#__it__() invoked by <
#__go__() invoked by >=
# class point:

#     def __str__(self):
#         return(

#         )

class Point:
    def __init__(self, a = 0, b = 0):
        self.x = a
        self.y = b

    def translate(self, deltax, deltay):
        self.x += deltax
        self.y += deltay
    
    def odistance(self):
        import math
        d = math.sqrt(self.x * self.x + self.y * self.y)
        return(d)
    
    def __str__(self):
        return('('+str(self.x)+','+str(self.y)+')')
    
    def __add__(self,p):
        return(Point(self.x + p.x, self.y + p.y))
    


p = Point(3, 4)
q = Point(7, 10)
print(P)
print(p + q)

p.odistance(), q.odistance


class Point:
    def __init__(self, a=0, b=0):
        import math
        self.r = math.sqrt(a * a + b * b)
        if a == 0:
            self.theta = 0
        else:
            self.theta = math.atan(b/a)
    
    def odistance(self):
        return(self.r)
    
    def translate(self, deltax, deltay):
        import math
        x = self.r * math.acos(self.theta)
        y = self.r * math.asin(self.theta)
        x += deltax
        y += deltay
        self.r = math.sqrt(x * x + y * y)
        if x == 0:
            self.theta = 0
        else:
            self.theta = math.atan(y/x)



#Timing your code
#How long does our code take to execute?
#Depends from one language to another
#Python has a library time with various useful funtion
#perf.time() is a performance counter
#Absolute value of perf.time() is not meaningful
#Compare two consecutive reading to get an internal
#Default unit is seconds

# import time
# start = time.perf_counter()
# # Execute some code
# end = time.perf_counter()
# elapsed = end - start

# #Create a timer class
# import time
# class Timer:

#     def __init__(self):
#         self._start_time = 0
#         self._elapsed_time = 0
    
#     def start(self):
#         self._start_time = time.perf_counter()
    
#     def stop(self):
#         self._elapsed_time = time.perf_counter() - self._start_time
    
#     def elapased(self):
#         return(self._elapsed_time)
    

# start starts the time
# stop records the elapsed time
# More sophisticated version in the actual code
# Pyhton executes 10 ** 7 operations per second


#Timer Class

# import time
# class TimerError(Exception):
#             """A custom exception used to report errors in use of Time class"""
# class Timer:
#     def __init__(self):
#         self._start_time = None
#         self._elapsed_time = None
    
#     def start(self):
#         """Start a new timer"""
#         if self._start_time is not None:
#             raise TimerError("Timer is running. Use .Stop()")
#         self._start_time = time.perf_counter()
    
#     def stop(self):
#         """Save the elapsed time and re-initialize timer"""
#         if self._start_time is None:
#             raise TimerError("Timer is not running. Use .start()")
#         self._start_time = time.perf_counter()
    
#     def elapsed(self):
#         """Report elapsed time"""
#         if self._elapsed_time is None:
#             raise TimerError("Timer has not been run yet. Use .Start()")
    
#     def __str__(self):
#         """print() prints elasped time"""
#         return(str(self._elapsed_time))
    
# t = Timer()
# for j in range(4, 9):
#     t.start()
#     n = 0
#     for i in range(10 ** j):
#         n = n+i

# #A real world problem
# for each sim card S:
#     for each Adhar number A:
#     check if Adhar details of S
#     match A 

Assume 



        

    



