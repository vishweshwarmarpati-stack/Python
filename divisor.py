def divide(dividend, divisor):

    if dividend == -2**31 and divisor == -1:
        return 2**31 - 1

    negative = False
    if (dividend < 0 and divisor > 0) or (dividend > 0 and divisor < 0):
        negative = True

    dividend = abs(dividend)
    divisor = abs(divisor)

    quotient = 0

    while dividend >= divisor:
        dividend -= divisor
        quotient += 1

    if negative:
        return -quotient
    else:
        return quotient


# CALLING THE FUNCTION
print(divide(int(input("Enter dividend: ")), int(input("Enter divisor: "))))
