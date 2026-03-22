# Write a Program to find the number of zero bits and one bit present in a number.

num = int(input("Enter an integer: "))

# setting up variables
ones = 0       
zeros = 0

tempnum = num   # can use number w/o changing original input

while tempnum:
    if tempnum&1:
        ones += 1  # increments "ones" when "True" is outputted
    else:
        zeros += 1   # increments when "False" is outputted
    tempnum >>= 1    # rightshift to go through each digit

print(f"There are {zeros} zeros and {ones} ones.")