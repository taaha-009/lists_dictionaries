#Dictionary

newdict = {}

newdict = {1: 'red', 2: 'blue'}
newdict = {'name': 'John', 1: [3, 4, 2]}
newdict = {'name': 'Ginny', 'age': 16}

print(newdict['name'])
print("address :", newdict.get('address'))

newdict['age'] = 28
print(newdict)

newdict['adress'] = 'KL'
print(newdict)

#remove an item
newdict.pop('age')
print(newdict)

#remove all items
newdict.clear()
print(newdict)


#Lists

list = ['Parrot', 'Wifies', 'Jaron', 'Juno', 'Spoke', 'Ro']
#length of list
print("Length: ", len(list))
#1st element
print("1st Element: ", list[0])
print(f"Last Element: {list[len(list)-1]}")
print("Last Element: ", list[-1])


#Append 
list.append('Pangi')
print("Updated List: ", list)

#Remove
list.remove('Jaron')
print("Updated List: ", list)

#Pop
list.pop(3)
print("Updated List: ", list)

#Sort
list.sort()
print("Sorted List: ", list)

#Reverse
list.reverse()
print("Reversed List: ", list)

#Multiply List
print("Multiplied List: ", list*2)

#Slice
list = list[:5]
print("Sliced List: ", list)

list.clear()
print("Updated List: ", list)