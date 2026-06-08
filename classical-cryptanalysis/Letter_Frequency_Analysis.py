import string
import matplotlib.pyplot as plt

def letter_frequency(text):
    ## Count occurrences of each letter in the text
    letter_counts = {letter: 0 for letter in string.ascii_lowercase}

    for char in text:
        if char in letter_counts:
            letter_counts[char] += 1

    ## Divide each count by total letters to get relative frequency
    total_letters = sum(letter_counts.values())

    normalized_counts = {
        letter: count / total_letters
        for letter, count in letter_counts.items()
    }

    ## Split into two parallel lists for easy plotting
    letters = list(normalized_counts.keys())
    frequencies = list(normalized_counts.values())

    return letters, frequencies

def plot_frequency(letters, frequencies):
    ## Display a bar chart of normalized letter frequencies
    plt.figure()
    plt.bar(letters, frequencies)
    plt.xlabel("Letters")
    plt.ylabel("Normalized Frequency")
    plt.title("Normalized Letter Frequency")

    plt.show()

def compare_frequencies(Intercepted_letters, Intercepted_Frequencies, Standard_Letters, Standard_Frequencies):
    ## Overlay intercepted and standard English frequencies for visual comparison
    plt.figure()
    plt.bar(Intercepted_letters, Intercepted_Frequencies, alpha=0.5, label="Intercepted Message")
    plt.bar(Standard_Letters, Standard_Frequencies, alpha=0.5, label="Standard English")
    plt.xlabel("Letters")
    plt.ylabel("Normalized Frequency")
    plt.title("Letter Frequency Comparison")
    plt.legend()

    plt.show()

def get_substitution_dict(Intercepted_Frequencies, Standard_Frequencies):
    ## Sort both frequency lists from most to least frequent
    sorted_intercepted = sorted(zip(Intercepted_Frequencies, string.ascii_lowercase), reverse=True)
    sorted_standard = sorted(zip(Standard_Frequencies, string.ascii_lowercase), reverse=True)
    
    # Map each ciphertext letter to the plaintext letter with matching frequency rank
    mapping = {cipher_char: plain_char for (_, cipher_char), (_, plain_char) in zip(sorted_intercepted, sorted_standard)}
    return mapping

def decrypt_message(text, substitutions):
    ## Replace each ciphertext character using the substitution mapping
    decrypted_text = ""
    for char in text:
        if char in substitutions:
            decrypted_text += substitutions[char]
        else:
            ## Keep characters not in the mapping as-is
            decrypted_text += char
    return decrypted_text

def main():
    ## Load and normalise the intercepted ciphertext
    with open("intercepted_message.txt", "r", encoding="utf-8") as file:
        text = file.read().lower()

    letters, frequencies = letter_frequency(text)

    plot_frequency(letters, frequencies)

    ## Standard English letter frequencies (a–z) (Oxford College Math Center, n.d.)
    Standard_Frequency = [0.08167, 0.01492, 0.02782, 0.04253, 0.12702, 0.02228,
                        0.02015, 0.06094, 0.06966, 0.00153, 0.00772, 0.04025,
                        0.02406, 0.06749, 0.07507, 0.01929, 0.00095, 0.05987,
                        0.06327, 0.09056, 0.02758, 0.00978, 0.02360, 0.00150,
                        0.01974, 0.00074]
    compare_frequencies(letters, frequencies, list(string.ascii_lowercase), Standard_Frequency)

    ## Build and display the cipher-to-plaintext letter mapping
    mapping = get_substitution_dict(frequencies, Standard_Frequency)
    print("\n--- Letter Mapping (Cipher -> Plain) ---")
    for cipher_char in string.ascii_lowercase:
        plain_char = mapping.get(cipher_char, "?")
        print(f"{cipher_char} --> {plain_char}")
    print("----------------------------------------\n")

    ## Apply the mapping and print a preview of the decrypted message
    decrypted = decrypt_message(text, mapping)
    print("Decrypted Message Preview:")
    print(decrypted)

if __name__ == "__main__":
    main()
