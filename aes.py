P = "1101011100101000"
K = "0100101011110101"

def xor(a, b):
    result = ""
    for i in range(len(a)):
        result += "0" if a[i] == b[i] else "1"
    return result

def complement(bits):
    result = ""
    for b in bits:
        result += "0" if b == "1" else "1"
    return result

def rot_nib(byte):
    return byte[4:] + byte[:4]

def shift_row(state):
    n0 = state[0:4]
    n1 = state[4:8]
    n2 = state[8:12]
    n3 = state[12:16]
    return n0 + n3 + n2 + n1

def gf_mult(a, b):
    p = 0
    for _ in range(4):
        if b & 1: p ^= a
        a = ((a << 1) ^ 0x3) & 0xF if a & 8 else (a << 1) & 0xF
        b >>= 1
    return p

def mix_columns(state):
    s00 = int(state[0:4],  2)
    s01 = int(state[4:8],  2)
    s10 = int(state[8:12], 2)
    s11 = int(state[12:16],2)

    new_s00 = s00 ^ gf_mult(4, s10)
    new_s10 = gf_mult(4, s00) ^ s10
    new_s01 = s01 ^ gf_mult(4, s11)
    new_s11 = gf_mult(4, s01) ^ s11

    return format(new_s00, '04b') + format(new_s01, '04b') + \
           format(new_s10, '04b') + format(new_s11, '04b')

W0 = K[0:8]
W1 = K[8:16]
W2 = xor(xor(W0, "10000000"), complement(rot_nib(W1)))
W3 = xor(W2, W1)
W4 = xor(xor(W2, "00110000"), complement(rot_nib(W3)))
W5 = xor(W4, W3)
Key0 = W0 + W1
Key1 = W2 + W3
Key2 = W4 + W5

print("══ المفاتيح ══")
print("Key0 :", Key0)
print("Key1 :", Key1)
print("Key2 :", Key2)

state = xor(P, Key0)
state = complement(state)
state = shift_row(state)
state = mix_columns(state)
state = xor(state, Key1)
state = complement(state)
state = shift_row(state)
state = xor(state, Key2)

print("\n══ التشفير ══")
print("Ciphertext :", state)