def rightmost_set_bit(n):
    if n == 0:
        return None  # no set bit
    value = n & -n
    position = (value.bit_length() - 1)  # 0-based position
    return value, position

num = int(input("Enter a number: "))
result = rightmost_set_bit(num)

if result:
    print(f"Rightmost set bit value: {result[0]}")
    print(f"Rightmost set bit position: {result[1]}")
else:
    print("No set bit found (number is 0).")