odd_count = 0

for i in range(10):
    user_number = int(input("Enter number: "))
    if user_number % 2 != 0:
        odd_count += 1

print("Number of odd numbers:", odd_count)