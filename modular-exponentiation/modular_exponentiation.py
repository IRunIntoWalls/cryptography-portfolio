def left_to_right(base, exp, mod):
    """
    Computes (base^exp) % mod using the Left-to-Right binary method.
    Processes the exponent bits from Most Significant Bit (MSB) to Least (LSB).
    """
    ## Convert exponent to binary string and strip the '0b' prefix
    bits = bin(exp)[2:]  
    result = 1
    
    print(f"Exponent bits (MSB to LSB): {bits}\n")
    print(f"{'Step':<6} {'Bit':<5} {'Operation':<45} {'Result':<8}")
    print("-" * 65)

    for i, bit in enumerate(bits):
        ## Step 1: Always square the current result
        result = (result * result) % mod
        op = f"square -> {result}"
        
        ## Step 2: If the current bit is 1, multiply by the original base
        if bit == '1':
            result = (result * base) % mod
            op += f", multiply -> {result}"
            
        print(f"{i+1:<6} {bit:<5} {op:<45} {result:<8}")

    return result


def right_to_left(base, exp, mod):
    """
    Computes (base^exp) % mod using the Right-to-Left binary method.
    Processes the exponent bits from Least Significant Bit (LSB) to Most (MSB).
    """
    result = 1
    current_base = base % mod ## Represents base^(2^i)
    e = exp

    print(f"Exponent: {exp} = {bin(exp)[2:]}b\n")
    print(f"{'Bit pos':<9} {'Bit':<5} {'Base power':<15} {'Multiply?':<11} {'Result':<8}")
    print("-" * 50)

    bit_pos = 0
    while e > 0:
        ## Extract the LSB (last bit) using bitwise AND
        bit = e & 1  
        
        if bit == 1:
            ## If bit is 1, accumulate the current base power into the result
            result = (result * current_base) % mod
            multiplied = "yes"
        else:
            multiplied = "no"
            
        print(f"{bit_pos:<9} {bit:<5} {current_base:<15} {multiplied:<11} {result:<8}")
        
        ## Square the base power for the next bit position
        current_base = (current_base * current_base) % mod
        
        ## Shift the exponent right to process the next bit
        e >>= 1  
        bit_pos += 1

    return result


def main():
    base, exp, mod = 7, 35, 53
    line_break = "=" * 65

    print(line_break)
    print("Left-to-Right Binary Method")
    print(line_break)
    ltr = left_to_right(base, exp, mod)
    print(f"\nResult: {base}^{exp} mod {mod} = {ltr}")

    print()
    print(line_break)
    print("Right-to-Left Binary Method")
    print(line_break)
    rtl = right_to_left(base, exp, mod)
    print(f"\nResult: {base}^{exp} mod {mod} = {rtl}")

if __name__ == "__main__":
    main()