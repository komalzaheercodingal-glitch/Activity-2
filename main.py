#  let's create an empty dictionary
dict = {}
print("Printing Empty Dictionary : ",dict)
# let's create dictionary with integer keys

dict = {1: "Apple", 2: "Banana"}
print("Printing Dictionary with integer keys : ", dict)
# dictionary with mixed keys

dict = {1: "Apple", "Name" : "Komal"}
print("Printing Dictionary with Different keys : ", dict)

print("Printing the first element through keys from the above dictionary : ",dict[1])

print("Printing the second element from the above dictionary through the key : ", dict["Name"])

# updating values in dictionary
dict[1] = "Orange"
print("Lets update values in dictionaries now , Apple ----> Orange ", dict)

# Adding more data in the dictionary

dict['Hobbies'] = "Mathematics and Coding"
print("Printing the Updated dictionary which have 'Hobbies' now : ", dict)

# lets delete a key
dict.pop(1)
print("Deleted the key '1' : ", dict)



# access a particular element just my thought process
print("Name :", dict["Name"])


# access a particular element
print("Name   :", dict.get('Name'))

dict.clear()

print("Printing the final dictionary now : ", dict)