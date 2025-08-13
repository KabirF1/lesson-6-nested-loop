lower = int(input("Enter lower range: "))
upper = int(input("Enter upper range: "))
print("these are the prime numbers")
for number in range(lower,upper+1):
    for divisor in range(2,number):
        if number%divisor==0:
            break
    else:
        print(number)         