import string

def Key_Generation():
    ## Prompt the user for a key and truncate or pad it to exactly 8 bytes for DES
    key = input("Please enter a key of any length: ")
    key = key[:8]  ## DES requires a fixed 8-character (64-bit) key
    padding_length = 8 - len(key)

    if padding_length == 0:
        return key
    
    ## PKCS#7 padding: fill remaining bytes with the character whose value equals the padding length
    padding_char = chr(padding_length)
    return key + (padding_char * padding_length)

def create_blocks(plaintext):
    ## Split plaintext into 8-byte blocks, padding the final block if necessary
    blocks = []
    for i in range(0, len(plaintext), 8):
        block = plaintext[i:i+8]
        if len(block) < 8:
            ## Apply PKCS#7 padding to the last block if it is shorter than 8 characters
            padding_length = 8 - len(block)
            padding_char = chr(padding_length)
            block += padding_char * padding_length
        blocks.append(block)
    return blocks

def text_to_bits(text):
    ## Convert a string to a flat list of bits (8 bits per character)
    bits = []
    for char in text:
        bin_val = format(ord(char), '08b')
        bits.extend([int(b) for b in bin_val])
    return bits

def premute(block_bits, TABLE):
    ## Reorder bits according to a permutation table (1-indexed)
    return [block_bits[i - 1] for i in TABLE]

def split_blocks(permuted_block):
    ## Split a 64-bit block into left (L) and right (R) 32-bit halves
    L = permuted_block[:32]
    R = permuted_block[32:]
    return L, R

def left_shift(bits, n):
    ## Perform a circular left shift of a bit list by n positions
    return bits[n:] + bits[:n]

def generate_subkeys(main_key_bits, PC1_TABLE, PC2_TABLE, SHIFT_SCHEDULE):
    ## Derive 16 round subkeys from the main key using PC-1, PC-2, and the shift schedule
    subkeys = []
    
    ## Apply PC-1 to reduce the 64-bit key to 56 bits (dropping parity bits)
    key_56 = premute(main_key_bits, PC1_TABLE)
    
    ## Split into two 28-bit halves for independent rotation
    C = key_56[:28]
    D = key_56[28:]
    
    for i in range(16):
        ## Rotate each half according to the round's shift schedule
        C = left_shift(C, SHIFT_SCHEDULE[i])
        D = left_shift(D, SHIFT_SCHEDULE[i])
        
        ## Combine halves and apply PC-2 to produce a 48-bit subkey
        combined = C + D
        subkey = premute(combined, PC2_TABLE)
        subkeys.append(subkey)
        
    return subkeys

def xor(bits1, bits2):
    ## XOR two equal-length bit lists element-wise
    return [b1 ^ b2 for b1, b2 in zip(bits1, bits2)]

def s_box_substitution(xor_result, S_BOXES):
    ## Compress 48 bits to 32 bits by passing each 6-bit chunk through its corresponding S-Box
    result = []
    for i in range(8):
        chunk = xor_result[i*6 : (i+1)*6]
        
        ## Row is determined by the first and last bits of the 6-bit chunk
        row = int(f"{chunk[0]}{chunk[5]}", 2)
        
        ## Column is determined by the four middle bits
        col_bits = "".join(map(str, chunk[1:5]))
        col = int(col_bits, 2)
        
        ## Look up the S-Box value and convert it to 4 bits
        val = S_BOXES[i][row][col]
        result.extend([int(b) for b in format(val, '04b')])
        
    return result

def bits_to_hex(bits):
    ## Convert a list of bits to a zero-padded 16-character uppercase hex string
    bit_str = "".join(map(str, bits))
    hex_str = hex(int(bit_str, 2))[2:].zfill(16).upper()
    return hex_str

def hex_to_bits(hex_str):
    ## Convert a 16-character hex string back to a 64-bit list
    bits = []
    binary_str = bin(int(hex_str, 16))[2:].zfill(64)
    for bit in binary_str:
        bits.append(int(bit))
    return bits

def bits_to_text(bits):
    ## Convert a flat list of bits back into an ASCII string (8 bits per character)
    chars = []
    for i in range(0, len(bits), 8):
        byte = bits[i:i+8]
        char_code = int("".join(map(str, byte)), 2)
        chars.append(chr(char_code))
    return "".join(chars)

def remove_padding(text):
    ## Strip PKCS#7 padding from the end of a decrypted string
    pad_len = ord(text[-1])
    ## Only remove padding if the value is a plausible PKCS#7 length (1–8)
    if pad_len <= 8:
        return text[:-pad_len]
    return text

def main():
    ## Standard DES permutation and lookup tables
    IP_TABLE = [
        58, 50, 42, 34, 26, 18, 10, 2,
        60, 52, 44, 36, 28, 20, 12, 4,
        62, 54, 46, 38, 30, 22, 14, 6,
        64, 56, 48, 40, 32, 24, 16, 8,
        57, 49, 41, 33, 25, 17, 9, 1,
        59, 51, 43, 35, 27, 19, 11, 3,
        61, 53, 45, 37, 29, 21, 13, 5,
        63, 55, 47, 39, 31, 23, 15, 7]
    
    ## Expansion table: expands the 32-bit R half to 48 bits for XOR with the subkey
    E_TABLE = [
        32, 1, 2, 3, 4, 5,
        4, 5, 6, 7, 8, 9,
        8, 9, 10, 11, 12, 13,
        12, 13, 14, 15, 16, 17,
        16, 17, 18, 19, 20, 21,
        20, 21, 22, 23, 24, 25,
        24, 25, 26, 27, 28, 29,
        28, 29, 30, 31, 32, 1]
    
    ## PC-1: selects and permutes 56 bits from the 64-bit key (drops parity bits)
    PC1_TABLE = [
        57, 49, 41, 33, 25, 17, 9, 1, 58, 50, 42, 34, 26, 18,
        10, 2, 59, 51, 43, 35, 27, 19, 11, 3, 60, 52, 44, 36,
        63, 55, 47, 39, 31, 23, 15, 7, 62, 54, 46, 38, 30, 22,
        14, 6, 61, 53, 45, 37, 29, 21, 13, 5, 28, 20, 12, 4]

    ## PC-2: selects 48 bits from the 56-bit combined key halves to form each subkey
    PC2_TABLE = [
        14, 17, 11, 24, 1, 5, 3, 28, 15, 6, 21, 10,
        23, 19, 12, 4, 26, 8, 16, 7, 27, 20, 13, 2,
        41, 52, 31, 37, 47, 55, 30, 40, 51, 45, 33, 48,
        44, 49, 39, 56, 34, 53, 46, 42, 50, 36, 29, 32]

    ## Number of left-rotation positions applied to key halves at each of the 16 rounds
    SHIFT_SCHEDULE = [1, 1, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 1]

    ## Eight 4x16 S-Boxes used to introduce non-linearity into the cipher
    S_BOXES = [
        ## S1
        [[14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7],
        [0, 15, 7, 4, 14, 2, 13, 1, 10, 6, 12, 11, 9, 5, 3, 8],
        [4, 1, 14, 8, 13, 6, 2, 11, 15, 12, 9, 7, 3, 10, 5, 0],
        [15, 12, 8, 2, 4, 9, 1, 7, 5, 11, 3, 14, 10, 0, 6, 13]],
        ## S2
        [[15, 1, 8, 14, 6, 11, 3, 4, 9, 7, 2, 13, 12, 0, 5, 10],
        [3, 13, 4, 7, 15, 2, 8, 14, 12, 0, 1, 10, 6, 9, 11, 5],
        [0, 14, 7, 11, 10, 4, 13, 1, 5, 8, 12, 6, 9, 3, 2, 15],
        [13, 8, 10, 1, 3, 15, 4, 2, 11, 6, 7, 12, 0, 5, 14, 9]],
        ## S3
        [[10, 0, 9, 14, 6, 3, 15, 5, 1, 13, 12, 7, 11, 4, 2, 8],
        [13, 7, 0, 9, 3, 4, 6, 10, 2, 8, 5, 14, 12, 11, 15, 1],
        [13, 6, 4, 9, 8, 15, 3, 0, 11, 1, 2, 12, 5, 10, 14, 7],
        [1, 10, 13, 0, 6, 9, 8, 7, 4, 15, 14, 3, 11, 5, 2, 12]],
        ## S4
        [[7, 13, 14, 3, 0, 6, 9, 10, 1, 2, 8, 5, 11, 12, 4, 15],
        [13, 8, 11, 5, 6, 15, 0, 3, 4, 7, 2, 12, 1, 10, 14, 9],
        [10, 6, 9, 0, 12, 11, 7, 13, 15, 1, 3, 14, 5, 2, 8, 4],
        [3, 15, 0, 6, 10, 1, 13, 8, 9, 4, 5, 11, 12, 7, 2, 14]],
        ## S5
        [[2, 12, 4, 1, 7, 10, 11, 6, 8, 5, 3, 15, 13, 0, 14, 9],
        [14, 11, 2, 12, 4, 7, 13, 1, 5, 0, 15, 10, 3, 9, 8, 6],
        [4, 2, 1, 11, 10, 13, 7, 8, 15, 9, 12, 5, 6, 3, 0, 14],
        [11, 8, 12, 7, 1, 14, 2, 13, 6, 15, 0, 9, 10, 4, 5, 3]],
        ## S6
        [[12, 1, 10, 15, 9, 2, 6, 8, 0, 13, 3, 4, 14, 7, 5, 11],
        [10, 15, 4, 2, 7, 12, 9, 5, 6, 1, 13, 14, 0, 11, 3, 8],
        [9, 14, 15, 5, 2, 8, 12, 3, 7, 0, 4, 10, 1, 13, 11, 6],
        [4, 3, 2, 12, 9, 5, 15, 10, 11, 14, 1, 7, 6, 0, 8, 13]],
        ## S7
        [[4, 11, 2, 14, 15, 0, 8, 13, 3, 12, 9, 7, 5, 10, 6, 1],
        [13, 0, 11, 7, 4, 9, 1, 10, 14, 3, 5, 12, 2, 15, 8, 6],
        [1, 4, 11, 13, 12, 3, 7, 14, 10, 15, 6, 8, 0, 5, 9, 2],
        [6, 11, 13, 8, 1, 4, 10, 7, 9, 5, 0, 15, 14, 2, 3, 12]],
        ## S8
        [[13, 2, 8, 4, 6, 15, 11, 1, 10, 9, 3, 14, 5, 0, 12, 7],
        [1, 15, 13, 8, 10, 3, 7, 4, 12, 5, 6, 11, 0, 14, 9, 2],
        [7, 11, 4, 1, 9, 12, 14, 2, 0, 6, 10, 13, 15, 3, 5, 8],
        [2, 1, 14, 7, 4, 10, 8, 13, 15, 12, 9, 0, 3, 5, 6, 11]]]
    
    ## P-Box permutation applied after S-Box substitution in each round
    P_TABLE = [
        16, 7, 20, 21, 29, 12, 28, 17, 
        1, 15, 23, 26, 5, 18, 31, 10, 
        2, 8, 24, 14, 32, 27, 3, 9, 
        19, 13, 30, 6, 22, 11, 4, 25]
    
    ## Inverse of the initial permutation, applied after the final round swap
    IP_INV_TABLE = [
        40, 8, 48, 16, 56, 24, 64, 32,
        39, 7, 47, 15, 55, 23, 63, 31,
        38, 6, 46, 14, 54, 22, 62, 30,
        37, 5, 45, 13, 53, 21, 61, 29,
        36, 4, 44, 12, 52, 20, 60, 28,
        35, 3, 43, 11, 51, 19, 59, 27,
        34, 2, 42, 10, 50, 18, 58, 26,
        33, 1, 41, 9, 49, 17, 57, 25]

    print("--- DES Cryptography Tool 2026 ---")
    choice = input("Would you like to (E)ncrypt or (D)ecrypt? ").upper()
    filename = input("Enter the filename (e.g., message.txt): ")
    
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = file.read().strip()
    except FileNotFoundError:
        print("Error: File not found.")
        return

    ## Collect the key and derive all 16 round subkeys
    key_text = Key_Generation()
    key_bits = text_to_bits(key_text)
    all_subkeys = generate_subkeys(key_bits, PC1_TABLE, PC2_TABLE, SHIFT_SCHEDULE)

    ## Decryption uses the same 16 rounds but with subkeys applied in reverse order
    if choice == 'D':
        all_subkeys = all_subkeys[::-1]
        ## Ciphertext is stored as 16-character hex blocks (one per 64-bit DES block)
        blocks = [data[i:i+16] for i in range(0, len(data), 16)]
    else:
        blocks = create_blocks(data)

    results = []

    for b in blocks:
        ## Step 1: Convert block to bits (text for encryption, hex for decryption)
        if choice == 'E':
            bit_list = text_to_bits(b)
        else:
            bit_list = hex_to_bits(b)

        ## Step 2: Apply the Initial Permutation and split into L and R halves
        permuted = premute(bit_list, IP_TABLE)
        L, R = split_blocks(permuted)

        ## Step 3: Run 16 Feistel rounds
        for round_num in range(16):
            R_expanded = premute(R, E_TABLE) ## Expand R from 32 to 48 bits
            xor_result = xor(R_expanded, all_subkeys[round_num]) ## Mix with round subkey
            s_output = s_box_substitution(xor_result, S_BOXES) ## Non-linear substitution
            p_output = premute(s_output, P_TABLE) ## Bit-level diffusion via P-Box
            temp_R = xor(L, p_output) ## New R = old L XOR f(R, subkey)
            L = R
            R = temp_R
        
        ## Step 4: Swap halves and apply the Inverse Initial Permutation
        combined_block = R + L
        final_bits = premute(combined_block, IP_INV_TABLE)

        ## Step 5: Encode output as hex (encryption) or ASCII text (decryption)
        if choice == 'E':
            results.append(bits_to_hex(final_bits))
        else:
            results.append(bits_to_text(final_bits))

    ## Assemble all blocks into the final output string
    output = "".join(results)

    ## Strip PKCS#7 padding from the last block after decryption
    if choice == 'D':
        output = remove_padding(output)
    
    print(f"\nResult:\n{output}")
    
    ## Write the result to disk
    with open("result.txt", "w", encoding="utf-8") as f:
        f.write(output)
    print("Result also saved to 'result.txt'")

if __name__ == "__main__":
    main()
