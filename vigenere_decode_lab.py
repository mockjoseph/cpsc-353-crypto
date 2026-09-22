import vigenere_cipher as vc


frequencies = {}
with open("ciphertext.txt") as f:
    cipher_text = f.readline()
    print(cipher_text)


# Get the frequency of each letter in cipher text to try and make best effort gusees as to what the key may be
for c in cipher_text:
    if c not in frequencies:
        frequencies[c] = 1
    else:
        frequencies[c] += 1

print(frequencies)

# Want to build candidate key / candidate key lengths to then try and search for "english looking" words

# First thing to do is to try and find out a key length, then we can try to come up with candidate keys
# that would be used to encode this message

# Going to take the idea that there may be a chance that an english word or phrase may be repeated wihtin the cipher text
# If this word or phrase is repeated at the same spot in the key, then we will obtain idential ciphertext chunks in the message

# Going to test all possible key lengths, meaning the key is either 1, 2, 3 ... up to the entire size of the message
# That means we can split the text into bite size chunks since the key is being repeated, then look to see if there is any matches
# if there happens to be matches, we can be somewhat certain we have an accurate cipher-text length, obviously within reason
# there will be many repeats of singular letters, 
for i in range(1, 30):
    bin_size = len(cipher_text) // bin_size
    bins = []
    for j in range(0, len(cipher_text), bin_size):
        bins.append(cipher_text[j:j + bin_size])

    # Now we have the list split into chunks, all correlating to a different key size
    # Check if there is any repeats?
    for bin in bins:
        
        pass
        
