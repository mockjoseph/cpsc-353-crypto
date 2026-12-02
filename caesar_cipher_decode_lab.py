import caesar_cipher as cc

# Will be used for comparison
ENGLISH_FREQ = {
    ' ': 0.18,
    'A': 0.0672, 'B': 0.0123, 'C': 0.0230, 'D': 0.0353, 'E': 0.1041,  'F': 0.0180,
    'G': 0.0164, 'H': 0.0500, 'I': 0.0574, 'J': 0.0012, 'K': 0.0063,  'L': 0.0328,
    'M': 0.0197, 'N': 0.0549, 'O': 0.0615, 'P': 0.0156, 'Q': 0.00078, 'R': 0.0492,
    'S': 0.0517, 'T': 0.0746, 'U': 0.0230, 'V': 0.0080, 'W': 0.0197,  'X': 0.0012,
    'Y': 0.0164, 'Z': 0.00061,
}
max_english_freq = " "
with open("ciphertext.txt", "r") as f:
    message = f.read()

print(message)

# Idea is to count the frequency of each letter and compare it normal english frequencies
# to make a best guess at the key

frequencies = {}

# Count occurence of each letter
for letter in message:
    if letter not in frequencies:
        frequencies[letter] = 1
    else:
        frequencies[letter] += 1

# Get the actual frequencies in percent form
# will also keep track of the max too
max_freq = 0
max_freq_char = ""
for letter, freq in frequencies.items():
    frequencies[letter] = freq / len(message)
    if frequencies[letter] > max_freq:
        max_freq_char = letter

print(max_freq_char)

# Now we will assume the shift is the letter of max_freq_char since space is the most frequent english used character
messgae_decoded = ""
# Key is 'T' which is a shift of 20
messgae_decoded = cc.dec(message)
print(messgae_decoded)