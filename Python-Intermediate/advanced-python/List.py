mylist = ["banana", "cherry", "apple"]
print(mylist)
print(len(mylist))
mylist.append("lemon")
print(mylist)

mylist.insert(1, "blueberry")

item = mylist.pop()
print(item)
print(mylist)
item1 = mylist.remove("cherry")
item2 = mylist.clear()
item3 = mylist.reverse()
item4 = mylist.sort()
new_list = sorted(mylist)
mylist1 = [0] * 5
print(mylist1)

mylist2 = [1, 2, 3, 4, 5]

new_list = mylist1 + mylist2
print(new_list)

mylist3 = [1, 2, 3, 4, 5, 6, 7, 8, 9]
a = mylist3[1:5]
a = mylist3[::-1]
print(a)

list_org = ["banana", "cherry", "apple"]
list_cpy =list_org.copy()
list_cpy = list_org[:]
list_cpy.append("lemon")
print(list_cpy)
print(list_org)

a = [1, 2, 3, 4, 5, 6]
b = [i*i for i in a]

print(a)
print(b)



