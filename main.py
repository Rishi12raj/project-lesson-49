def longestconsecutiveones(n):
    maxcount = 0
    currentcount = 0

    while n > 0:
        if n & 1:
            currentcount += 1
        else:
            maxcount = max(maxcount, currentcount)
            currentcount = 0

        n >>= 1

    maxcount = max(maxcount, currentcount)
    return maxcount

n=int(input("Enter your number : "))
print("Longest consecutive 1's length : ",longestconsecutiveones(n))