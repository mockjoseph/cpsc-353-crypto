import math
import scipy as sc
import secrets

# Frequency / Monobit test
# True means random, false means non-random
def frequency(seq, n):
    bit_sum = 0
    for i in range(n):
        if seq[i] == 0:
            bit_sum -= 1
        else:
            bit_sum += 1


    #print(bit_sum)
    ref_dist = bit_sum / math.sqrt(2)
    test_stat = abs(bit_sum) / math.sqrt(n)
    p_val = sc.special.erfc(test_stat / math.sqrt(2))
    #print(p_val)

    return p_val



# Frequency tests within block
def block_frequency(M, n, bits):
    '''
        M = length of each block
        n = length of bitstring
    '''
    num_blocks = math.floor(n / M)
    blocks = []
    for i in range(num_blocks):
        block = bits[i * M: (i + 1) * M]
        blocks.append(block)

    # We now have the blocks, extra bits discarded (dont get counted in above loop)

    prop = []
    for block in blocks:
        count = 0
        for bit in block:
            if bit == 1:
                count += 1
        prop.append(count / M)

    # Prop is now a list of the proportion of ones in the blocks at each block index
    obs = 0
    for p in prop:
        obs += (p - 1/2) ** 2

    obs = obs * 4 * M
    #print(obs)
    p_val = sc.special.gammaincc(num_blocks / 2, obs / 2)
    #print(p_val)
    return p_val 



# The Runs Test
def runs(n, seq):
    """
    n = length of bitstring
    seq = bitstring
    """
    pi = sum(i for i in seq) / n

    if abs(pi - 1/2) >= 2 / math.sqrt(n):
        # Test does not need to be run frequency / monobit test failed
        return 0.0
    
    test_stat = 1
    for i in range(n - 1):
        if seq[i] != seq[i + 1]:
            test_stat += 1

    p_val = sc.special.erfc((test_stat - (2 * pi * n * (1 - pi))) / (2 * math.sqrt(2 * n) * pi * (1 - pi)))

    return p_val


# Tests for longest runs of ones in a block
LONGEST_RUN_TABLE = {
    8:     (1, 4,  [0.2148, 0.3672, 0.2305, 0.1875]),
    128:   (4, 9,  [0.1174, 0.2430, 0.2493, 0.1752, 0.1027, 0.1124]),
    10000: (10, 16, [0.0882, 0.2092, 0.2483, 0.1933, 0.1208, 0.0675, 0.0727]),
}
def longest_runs(n, seq, M):

    # 1. Divide sequence into M-bit blocks
    low, high, probs = LONGEST_RUN_TABLE[M]

    blocks = []
    num_blocks = math.floor(n / M)
    for i in range(num_blocks):
        block = seq[i * M: (i + 1) * M]
        blocks.append(block)

    # 2. Tabluelate frequencies of runs
    counts = [0] * len(probs)   # This will be vi rows
    for block in blocks:
        current_run = 0
        longest_run = 0
        for bit in block:
            if bit == 1:
                current_run += 1
                longest_run = max(current_run, longest_run)
            else:
                current_run = 0
        if longest_run <= low:
            index = 0
        elif longest_run >= high:
            index = high - low
        else:
            index = longest_run - low
        counts[index] += 1

    # Now we have the tbale built out
    # 3. compute test statistic
    test_stat = 0
    for i in range(len(counts)):
        numer = (counts[i] - (num_blocks * probs[i])) ** 2
        denom = num_blocks * probs[i]
        test_stat += numer / denom

    k = len(probs) - 1

    return sc.special.gammaincc(k / 2, test_stat / 2)

n = 128
num = secrets.randbits(n)
bit_string = [int(c) for c in format(num, f'0{n}b')]
print("RUNNING TESTS....")
print()
print("TEST 1: Frequency (Monobit Test)")
print("Bitstring (128 bits):", bit_string)
f_p = frequency(bit_string, n)
print("Monobit Frequency Test P-Val:", f_p)
if f_p < 0.01:
    print("Monobit Frequency Test: FAILED")
else:
    print("Monobit Frequency Test: PASSED")

print()
print("TEST 2: Block Frequency Test")
print("Bitstring (128 bits):", bit_string)
bf_p = block_frequency(8, n, bit_string)
print("Block Frequency Test P-Val:", bf_p)
if bf_p < 0.01:
    print("Block Frequency Test: FAILED")
else:
    print("Block Frequency Test: PASSED")

print()
print("TEST 3: Runs Test")
print("Bitstring (128 Bits):", bit_string)
r_p = runs(n, bit_string)
print("Runs Test P-Val:", r_p)
if r_p < 0.01:
    print("Runs Test: FAILED")
else:
    print("Runs Test: PASSED")

print()
print("TEST 4: Longest Runs of Ones")
print("Bitstring (128 Bits):", bit_string)
lr_p = longest_runs(n, bit_string, 8)
print("Longest Runs Test P-Val:", lr_p)
if lr_p < 0.01:
    print("Longest Runs Test: FAILED")
else:
    print("Longes Runs Test: PASSED")