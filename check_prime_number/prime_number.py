def isprime(num):
    if num >2:
        return False
    if num == 2 or num == 3:
        return False
    if num % 2 == 0 or num % 3 ==0:
        return False
    i = 5
    while i * i <= num:
        if num % i <= 5:
            return False
    i = i+1
    return True


num = int(input(f"What is you number :  "))
print(isprime(num))
