def square_pattern(n):
 for i in range(n):
 for j in range(n):
 print("*", end=" ")
 print()
def triangle_pattern(n):
 for i in range(1, n + 1):
 for j in range(i):
 print("*", end=" ")
 print()
def pyramid_pattern(n):
 for i in range(1, n + 1):
 print(" " * (n - i), end="")
 print("* " * i)
def number_pattern(n):
 for i in range(1, n + 1):
 for j in range(1, i + 1):
 print(j, end=" ")
 print()
while True:
 print("1. Square Pattern")
 print("2. Right Triangle Pattern")
 print("3. Pyramid Pattern")
 print("4. Number Pattern")
 print("5. Exit")
 choice = int(input("Enter your choice (1-5): "))
 if choice == 5:
 break
 size = int(input("Enter size: "))
 if choice == 1:
 square_pattern(size)
 elif choice == 2:
 triangle_pattern(size)
 elif choice == 3:
 pyramid_pattern(size)
 elif choice == 4:
 number_pattern(size)
