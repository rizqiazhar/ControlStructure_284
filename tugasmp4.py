print("=" * 50)
print("TASK 4: Print Odd Numbers")
print("=" * 50)

n = int(input("Enter the value of n: "))

print(f"Odd numbers up to {n}:")
for i in range(1, n + 1):
    if i % 2 != 0:
        print(i, end=" ")
print()

print()
