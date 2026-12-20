thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist)

listA = [1, 2, 3, 4, 5]
listB = [True, False, False]

print(len(thislist))
print(type(thislist))

listC = list(("apple", "banana", "cherry")) # note the double round-brackets
print(type(listC))

#Access list

print(thislist[2]) #cherry
print(thislist[-1]) #mango

#access in range

print(thislist[2:5]) #cherry, orange, kiwi: last index is excluded
print(thislist[:4]) #apple, banana, cherry, orange: start index is default 0
print(thislist[2:]) #cherry, orange, kiwi, melon, mango: end index is default last index
print(thislist[-4:-1]) #orange, kiwi, melon: negative indexing
print(thislist[-4:]) #orange, kiwi, melon, mango: negative indexing with default end index


#Change Item Value

thislist[1] = "blackcurrant"
print(thislist)

thislist[1:3] = ["watermelon", "grapes"]
print(thislist)

#Insert/Append Items

thislist.insert(4, "pineapple") # inserts the given value at given index
print(thislist)

thislist.append("papaya") #puts the value to the back of the list
print(thislist)

#Extend List

thislis2 = ["cucumber", "tomato", "potato"]
thislist.extend(thislis2) #adds the values of the given list to the end of the list
print(thislist)

thislis2.extend(thislist) #adds the values of the given list to the end of the list: different order as above
print(thislis2)

#Remove Item

thislist.remove("mango") #removes the given value from the list
print(thislist)

thislist.pop(1) #removes the item at the given index
print(thislist)

thislist.pop() #removes the last item in the list: default is last index
print(thislist)

del thislist[0] #removes the item at the given index
print(thislist)

del thislist #removes the list completely: deletes the list variable from memory
#print(thislist) #this will raise an error because the list no longer exists

thislis2.clear() #removes all items from the list
print(thislis2)

for x in thislis2:
  print(x)

i = 0
while i < len(thislis2):
  print(thislis2[i])
  i += 1

#List checking

if "apple" in thislis2:
  print("Yes, 'apple' is in the list")

else:
    print("No, 'apple' is not in the list")

#Sorting List

thislis2.sort() #sorts the list in ascending order
print(thislis2)


