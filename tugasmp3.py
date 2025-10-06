print("=" * 50)
print("TASK 3: Fibonacci Series")
print("=" * 50)

n = int(input("Enter the number of terms: "))

a, b = 0, 1
count = 0

if n <= 0:
    print("Please enter a positive integer")
elif n == 1:
    print(f"Fibonacci series: {a}")
else:
    print("Fibonacci series:")
    while count < n:
        print(a, end=" ")
        c = a + b
        a = b
        b = c
        count += 1
    print()

print()