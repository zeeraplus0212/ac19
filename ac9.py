# Input from user
decimal = int(input("Enter a decimal number: "))

# List to store binary digits
binary = []

# Outer loop
while decimal > 0:
    # Inner loop
    for i in range(1):
        remainder = decimal % 2
        binary.append(str(remainder))
        decimal = decimal // 2

# Reverse the binary list to get correct order
binary.reverse()

# Output the binary number
print("Binary representation:", ''.join(binary))
