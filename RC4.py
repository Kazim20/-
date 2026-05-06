def rc4(text, key, n):
    N = 2 ** n
    S = list(range(N))
    T = []

    for i in range(N):
        T.append(key[i % len(key)])

    j = 0
    for i in range(N):
        j = (j + S[i] + T[i]) % N
        S[i], S[j] = S[j], S[i]

    i = 0
    j = 0
    k_list = []

    for x in range(len(text)):
        i = (i + 1) % N
        j = (j + S[i]) % N
        S[i], S[j] = S[j], S[i]
        temp = (S[i] + S[j]) % N
        k = S[temp]
        k_list.append(k)

    c = []
    for i in range(len(text)):
        c.append(text[i] ^ k_list[i])

    return c, k_list

text = [5, 12, 8, 6, 7, 10, 3]
key  = [11, 4, 9, 2, 13]
n    = 4

cipher, ks = rc4(text, key, n)
print("K:", ks)
print("C:", cipher)