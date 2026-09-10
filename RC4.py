def rc4(text, key): S = list(range(256)) j = 0
for i in range(256):
    j = (j + S[i] + key[i % len(key)]) % 256
    S[i], S[j] = S[j], S[i]

i = j = 0
result = []

for x in text:
    i = (i + 1) % 256
    j = (j + S[i]) % 256
    S[i], S[j] = S[j], S[i]
    result.append(x ^ S[(S[i] + S[j]) % 256])

return result
text = [1, 2, 3, 4] key = [5, 6, 7]
print(rc4(text, key))
