num = int(input("Enter a number: "))
original = num
temp = num
count = 0
total = 0

while temp > 0:
    count += 1
    temp //= 10

while num > 0:
    digit = num % 10
    total += digit ** count
    num //= 10

if total == original:
    print("Armstrong number")
else:
    print("Not Armstrong number")