import random

def to_binary(n):
    if n == 0:
        return [0]
    bits = []
    while n:
        bits.insert(0, n % 2)  # directly insert at front
        n //= 2
    return bits


def check_bit(num):
    binary = to_binary(num)
    print(f"Binary of {num}:", binary)

    pos = random.randint(0, len(binary) - 1)
    bit = binary[pos]

    print(f"Random position: {pos}")
    print(f"Bit at that position: {bit}")
    print("Result:", bit == 1)


# Example
check_bit(45)
