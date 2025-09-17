mytuple = ("Max",)
print(type(mytuple))
mytuple1 = tuple(["Max", 28, "Boston"])
print(mytuple1)

item = mytuple1[0]

print(item)
if "Max" in mytuple:
    print("Yes")
else:
    print("No")

for i in mytuple1:
    print(i)


my_tuple = ('a', 'p', 'p', 't', 'e')

print(my_tuple.index('a'))

my_list = list(my_tuple)
print(my_list)

my_tuple2 = tuple(my_list)
print(my_tuple2)


a = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)

b = a[2:5]
print(b)

mytuple1 = tuple(["Max", 28, "Boston"])

name, age, city = mytuple1
print(name)
print(age)
print(city)

my_tup = (0, 2, 3, 4, 5)

i1, *i2, i3 = my_tup

import sys
my_list = [0, 1, 2, "hello", True]
my_tupp = [0, 1, 2, "hello", True]
print(sys.getsizeof(my_list), "bytes")
print(sys.getsizeof(my_tupp), "bytes")

import timeit
print(timeit.timeit(stmt="[0, 1, 2, 3, 4, 5]", number=10))
print(timeit.timeit(stmt="(0, 1, 2, 3, 4, 5)", number=10))

