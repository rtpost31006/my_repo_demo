cart = ["apples", "bananas", "cherries"] #you can store any data type in your list
print(cart)
cart.append("donuts") #adding things to our list
cart.append("milk")
cart.append("eggs")
print(cart)

cart.remove("cherries")
cart.pop(1) #removes at index place
print(cart)
cart.pop() #will treat it as a stack and pop the last item that was put on the list
print(cart)
cart.append("bananas")
cart.append("bananas")
print(cart)
cart.sort()
print(cart)

#slicing
fruit = cart[0:3]
print(fruit)

#count how many times bananas is in the list
count = cart.count("bananas")
print(count)


squares = [] #empty list
for i in range(1,10):
    squares.append(i*i)
print(squares)

#list comprehension for items that start with b
b_items = [item for item in cart if item.startswith("b") ]
print(b_items)

inventory = [0]*10 #list of size ten all full with default value 0
inventory[4] = 100
print(inventory)

#sets
book_genres={"romance"} #curly braces with no values creates dictionary by default 
book_genres.add("science fiction") #not use append like lists, you use add for a set
book_genres.add("mystery")
print(book_genres)
aset=set() #creates empty set

lst = [1,1,2,2,3,3,4,4,5,5]
unique = set(lst)
print(unique)

#hash maps are called dictionarys in python

fav_snacks={"Kathleen":"pizza", "Steve":"chips", "Patrick":"nutella"}

steve=fav_snacks["Steve"] 
print(steve)

for key in fav_snacks:
    print(fav_snacks[key])

for key, value in fav_snacks.items(): #.items you must use to get both key and value. if u omit .items() then you only get the key
    print(key,value)

if "Jack" in fav_snacks:
    print(fav_snacks["Jack"])
else:
    fav_snacks["Jack"] = "ice cream"

print("hello world")


