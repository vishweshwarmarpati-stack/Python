def reverse(x):
    INT_MAX = 2**31 - 1
    INT_MIN = -2**31

    sign = -1 if x < 0 else 1
    x = abs(x)

    result = 0
    while x != 0 :
        digit = x % 10
        x = x // 10
        if result > INT_MAX // 10 :
            return 0
        
        result = result * 10 + digit

    result = sign*result 
    
    if result < INT_MIN or result > INT_MAX:
        return 0
    
    return result

# TRACKING INPUT FROM USER
num = int(input("Enter a number: "))
print("Reversed number:", reverse(num))