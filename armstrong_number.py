num = int( input("Enter a number to see if it is an Armstrong number or not: "))
sum = 0
temp = num
power = 0
while temp > 0:
    power = power + 1
    temp //= 10
temp = num
while temp > 0:
    digit = temp % 10
    sum += digit ** power
    temp //= 10
if num == sum:
    print("entrered number is an Armstrong number")
else:
    print("entered number is not an armstrong number")
