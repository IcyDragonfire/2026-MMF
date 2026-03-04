import random

fruit_list = ['apple', 'banana', 'cherry', 'dragon fruit']
colour_list = ['red / green', 'yellow', 'red', 'pink']

first_fruit = fruit_list[0]
first_colour = colour_list[0]

# find the position of the selected item
fruit_index = fruit_list.index(first_fruit)

first_colour = colour_list[fruit_index]

print(f"first fruit: {first_fruit} | first colour: {first_colour}")