def lfsr(reg, taps):
    fb = 0
    for t in taps:
        fb ^= reg[t]
    out = reg[-1]
    reg.pop()
    reg.insert(0, fb)
    return out

def combine(a, b, c):
    return (a & b) ^ c

def text_to_bits(text):
    bits = []
    for ch in text:
        b = bin(ord(ch))[2:].zfill(8)
        for bit in b:
            bits.append(int(bit))
    return bits

def bits_to_text(bits):
    text = ""
    for i in range(0, len(bits), 8):
        byte = bits[i:i+8]
        num = int("".join(str(b) for b in byte), 2)
        text += chr(num)
    return text

print("LFSR Stream Cipher")
text = input("Enter text: ")
reg1 = [int(x) for x in input("Enter LFSR1: ")]
reg2 = [int(x) for x in input("Enter LFSR2: ")]
reg3 = [int(x) for x in input("Enter LFSR3: ")]
taps1 = [int(x) for x in input("Enter taps for LFSR1: ").split()]
taps2 = [int(x) for x in input("Enter taps for LFSR2: ").split()]
taps3 = [int(x) for x in input("Enter taps for LFSR3: ").split()]

plain_bits = text_to_bits(text)
keystream = []

for i in range(len(plain_bits)):
    x1 = lfsr(reg1, taps1)
    x2 = lfsr(reg2, taps2)
    x3 = lfsr(reg3, taps3)
    k = combine(x1, x2, x3)
    keystream.append(k)

cipher_bits = [p ^ k for p, k in zip(plain_bits, keystream)]

print("Keystream:", keystream)
print("Cipher bits:")
print(" ".join(str(bit) for bit in cipher_bits))