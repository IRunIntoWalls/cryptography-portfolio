import math

def generate_valid_keys(m):
    ## Generates all valid (a, b) key pairs for an affine cipher over an alphabet of size m
    valid_keys = []
    for a in range(1, m):
        if math.gcd(a, m) == 1:  ## a must be coprime to m so that decryption is possible
            for b in range(m):
                valid_keys.append((a, b))
    return valid_keys

def affine_decrypt(ciphertext, a, b, m):
    ## Decrypts ciphertext using the affine formula: x = a_inv * (y - b) mod m
    plaintext = ""
    a_inv = mod_inverse(a, m)  ## Modular inverse of a is required to reverse the encryption

    if a_inv is None:
        return None  ## Skip this key if no inverse exists (should not occur for valid keys)
    
    for char in ciphertext:
        if char.isalpha():  ## Only decrypt alphabetic characters
            y = ord(char) - ord('a')  ## Convert letter to integer in range 0–25
            x = (a_inv * (y - b)) % m  ## Apply the affine decryption formula
            plaintext += chr(x + ord('a'))  ## Convert integer back to a letter
        else:
            plaintext += char  ## Preserve non-alpha characters
    return plaintext

def mod_inverse(a, m):
    ## Finds the modular inverse of a mod m ((a * x) % m == 1)
    a = a % m
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None ## No inverse exists if a and m share a common factor

def score_text(text):
    ## Scores a decrypted string by counting occurrences of common English words/fragments
    ## Higher scores indicate the text is more likely to be valid English
    common_words = ['the', 'and', 'ing', 'this', 'that', 'with']
    score = 0
    for word in common_words:
        score += text.count(word)
    return score

def main():
    ## Load and normalise the intercepted ciphertext
    with open("intercepted_message.txt", "r", encoding="utf-8") as file:
        text = file.read().lower()

    m = 26 ## Standard English alphabet size

    ## Generate every key pair (a, b) that produces an invertible affine cipher
    valid_keys = generate_valid_keys(m)

    ## Track the best decryption candidate across all keys
    best_score = -1
    best_key = (0, 0)
    best_plaintext = ""

    for a, b in valid_keys:
        decrypted_message = affine_decrypt(text, a, b, m)
        if decrypted_message:
            current_score = score_text(decrypted_message)
            
            ## Update best result if this key produces more readable English
            if current_score > best_score:
                best_score = current_score
                best_key = (a, b)
                best_plaintext = decrypted_message

    ## Print the most likely decryption
    print(f"--- Best Candidate Found ---")
    print(f"Key: a={best_key[0]}, b={best_key[1]}")
    print(f"Score: {best_score}")
    print(f"Message: {best_plaintext}")

if __name__ == "__main__":
    main()
