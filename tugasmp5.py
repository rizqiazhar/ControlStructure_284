print("=" * 50)
print("TASK 5: Number Pattern Design")
print("=" * 50)

n = int(input("Enter the value of n: "))

for i in range(1, n + 1):
    for j in range(i):
        print(i, end=" ")
    print()