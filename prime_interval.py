def primes(start, end):
    result = []
    for num in range(start, end+1):
        if num >1:
            for i in range(2, num):
                if num%i == 0:
                    break
            else:
                result.append(num)
    return result

start = int(input("Enter value of starting number:"))
end = int(input("Enter value of ending number:"))
print("Primes number between are :", primes(start, end))



"""def is_prime(n):
    if n<=1:
        return False
    
    for i in range(2, n):
        if n%i == 0:
            return False
    return True
            
n=int(input("Enter prime number:"))
print(is_prime(n))       """