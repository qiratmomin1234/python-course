upper_range = int (input("Enter a upper range: "))
lower_range = int (input("Enter a lower range: "))

print ("the prime numbers between", upper_range, "and", lower_range, "are: ")

prime_numbers = []

for num in range(lower_range, upper_range + 1):
    if num > 1:
        for i in range(2, num):
            if (num % i) == 0:
                break
        else:
            prime_numbers.append(num)

print(prime_numbers)