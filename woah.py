start = int(input("Enter start of range: "))
end = int(input("Enter end of range: "))

squares = [x**2 for x in range(start, end+1)]

even_squares = [num for num in squares if num % 2 == 0]
odd_squares = [num for num in squares if num % 2 != 0]

print("Squares:", squares)
print("Even Squares:", even_squares)
print("Odd Squares:", odd_squares)