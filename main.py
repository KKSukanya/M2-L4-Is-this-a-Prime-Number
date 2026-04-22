# 1) Input range
lower = int(input("Enter the lower limit: "))
upper = int(input("Enter the upper limit: "))

# 2) Print range message
print(f"Prime numbers between {lower} and {upper} are:")

# 3) Loop through each number in range
for num in range(lower, upper + 1):
    
    # 4) Check if number is greater than 1
    if num > 1:
        
        # 5) Check if num is prime
        for i in range(2, num):
            if num % i == 0:
                break   # Not prime
        
        # 6) If loop didn't break → prime
        else:
            print(num)