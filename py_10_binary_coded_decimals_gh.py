#!/usr/bin/env python3
"""
Chapter 10: Binary Coded Decimal (BCD)
Demonstrates BCD encoding and arithmetic
"""

def decimal_to_bcd(decimal_num):
    """Convert decimal number to BCD (each digit → 4 bits)"""
    decimal_str = str(abs(int(decimal_num)))
    bcd = ""
    
    for digit in decimal_str:
        bcd += format(int(digit), '04b')
    
    return bcd

def bcd_to_decimal(bcd_str):
    """Convert BCD to decimal"""
    # Split into 4-bit groups
    if len(bcd_str) % 4 != 0:
        raise ValueError("BCD string length must be multiple of 4")
    
    decimal_str = ""
    for i in range(0, len(bcd_str), 4):
        nibble = bcd_str[i:i+4]
        digit = int(nibble, 2)
        
        if digit > 9:
            raise ValueError(f"Invalid BCD nibble: {nibble} (value {digit} > 9)")
        
        decimal_str += str(digit)
    
    return int(decimal_str)

def is_valid_bcd(bcd_str):
    """Check if a binary string is valid BCD"""
    if len(bcd_str) % 4 != 0:
        return False, "Length must be multiple of 4"
    
    for i in range(0, len(bcd_str), 4):
        nibble = bcd_str[i:i+4]
        value = int(nibble, 2)
        if value > 9:
            return False, f"Invalid nibble {nibble} (value {value} exceeds 9)"
    
    return True, "Valid BCD"

def bcd_add(bcd1, bcd2):
    """Add two BCD numbers"""
    # Convert to decimal, add, convert back
    dec1 = bcd_to_decimal(bcd1)
    dec2 = bcd_to_decimal(bcd2)
    result = dec1 + dec2
    return decimal_to_bcd(result)

def display_bcd_breakdown(decimal_num):
    """Display BCD encoding breakdown"""
    bcd = decimal_to_bcd(decimal_num)
    decimal_str = str(abs(int(decimal_num)))
    
    print(f"\nDecimal: {decimal_num}")
    print("Digit | BCD")
    print("------|-----")
    
    for i, digit in enumerate(decimal_str):
        nibble = bcd[i*4:(i+1)*4]
        print(f"  {digit}   | {nibble}")
    
    print(f"\nComplete BCD: {bcd}")
    return bcd

def main():
    print("=" * 60)
    print("CHAPTER 10: Binary Coded Decimal (BCD)")
    print("=" * 60)
    
    # Example 1: BCD Encoding Table
    print("\n--- Example 1: BCD Encoding (0-9) ---")
    print("Decimal | BCD")
    print("--------|-----")
    for i in range(10):
        bcd = format(i, '04b')
        print(f"   {i}    | {bcd}")
    
    # Example 2: Decimal to BCD
    print("\n--- Example 2: Decimal to BCD Conversion ---")
    test_numbers = [7, 23, 465, 1234]
    
    for num in test_numbers:
        bcd = display_bcd_breakdown(num)
    
    # Example 3: BCD to Decimal
    print("\n--- Example 3: BCD to Decimal Conversion ---")
    bcd = "100101100111"
    print(f"BCD: {bcd}")
    print("\nBreaking into nibbles:")
    
    for i in range(0, len(bcd), 4):
        nibble = bcd[i:i+4]
        digit = int(nibble, 2)
        print(f"  {nibble} = {digit}")
    
    decimal = bcd_to_decimal(bcd)
    print(f"\nDecimal: {decimal}")
    
    # Example 4: Invalid BCD
    print("\n--- Example 4: Valid vs Invalid BCD ---")
    test_cases = [
        ("01001001", "Valid - represents 49"),
        ("11001000", "Invalid - 1100 = 12 > 9"),
        ("00010010", "Valid - represents 12"),
        ("10100101", "Invalid - 1010 = 10 > 9")
    ]
    
    for bcd, description in test_cases:
        valid, message = is_valid_bcd(bcd)
        status = "✓" if valid else "✗"
        print(f"{status} {bcd}: {description}")
        print(f"  {message}")
    
    # Example 5: BCD Addition
    print("\n--- Example 5: BCD Addition ---")
    bcd1 = decimal_to_bcd(23)
    bcd2 = decimal_to_bcd(45)
    
    print(f"  {bcd_to_decimal(bcd1):3d} → {bcd1}")
    print(f"+ {bcd_to_decimal(bcd2):3d} → {bcd2}")
    print("  " + "-" * 20)
    
    result = bcd_add(bcd1, bcd2)
    print(f"  {bcd_to_decimal(result):3d} → {result}")
    
    # Show nibble-by-nibble
    print("\nBreakdown:")
    print(f"  {bcd1} (23)")
    print(f"  0010 0011")
    print(f"    2    3")
    print()
    print(f"  {bcd2} (45)")
    print(f"  0100 0101")
    print(f"    4    5")
    print()
    print(f"  {result} (68)")
    print(f"  0110 1000")
    print(f"    6    8")
    
    # Example 6: BCD vs Pure Binary
    print("\n--- Example 6: BCD vs Pure Binary Comparison ---")
    test_num = 95
    
    print(f"Decimal: {test_num}")
    print(f"Pure Binary:     {format(test_num, '08b')} (8 bits)")
    print(f"BCD:             {decimal_to_bcd(test_num)} (8 bits)")
    
    print("\nPure Binary breakdown:")
    binary = format(test_num, 'b')
    print(f"  {binary} = ", end="")
    for i, bit in enumerate(reversed(binary)):
        if bit == '1':
            power = i
            print(f"2^{power}", end="")
            if i < len(binary) - 1:
                print(" + ", end="")
    print(f" = {test_num}")
    
    print("\nBCD breakdown:")
    bcd = decimal_to_bcd(test_num)
    print(f"  {bcd}")
    print(f"  {bcd[:4]} {bcd[4:]}")
    print(f"    9     5")
    
    # Example 7: Applications
    print("\n--- Example 7: When to Use BCD ---")
    print("\nAdvantages:")
    print("  ✓ Easy decimal-to-binary conversion")
    print("  ✓ No conversion errors for decimal values")
    print("  ✓ Simple display on 7-segment displays")
    print("  ✓ Used in calculators, digital clocks")
    
    print("\nDisadvantages:")
    print("  ✗ Uses more bits than pure binary")
    print("  ✗ Arithmetic is more complex")
    print("  ✗ 6 bit patterns wasted per nibble (10-15 unused)")
    
    print("\n" + "=" * 60)
    print("Key Concepts:")
    print("- BCD: Each decimal digit encoded in 4 bits")
    print("- Valid BCD nibbles: 0000-1001 (0-9)")
    print("- Invalid: 1010-1111 (10-15)")
    print("- Each digit independent in BCD")
    print("- More bits than binary, but easier decimal conversion")
    print("=" * 60)

if __name__ == "__main__":
    main()
