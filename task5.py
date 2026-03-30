def square_generator(n):
    for i in range(n):
        yield i * i

# Normal list
squares_list = [i * i for i in range(5)]
print("\nList:", squares_list)
print("List type:", type(squares_list))

# Generator
squares_gen = square_generator(5)
print("Generator type:", type(squares_gen))

print("Generated values:")
for num in squares_gen:
    print(num)