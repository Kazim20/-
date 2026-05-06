def lfsr_simple():
    L = int(input("LFSR length (L): "))
    s_input = input("Connected stages s[1] s[2]: ")
    S = [int(x) for x in s_input.split()]
    initial = input("Initial bits sequence: ")
    m = int(input("Number of keystream bits (m): "))

    if len(initial) != L or len(S) != 2 or any(s < 0 or s >= L for s in S):
        print("Invalid input parameters")
        return

    R = [int(initial[i]) for i in range(L)]
    ks = []
    print(f"\nLFSR: L={L}, S={S}, Initial={initial}, m={m}")
    print(f"Initial R: {R}")

    j = 0
    while j < m:
        fb = R[S[0]] ^ R[S[1]]
        ks.append(R[0])
        for i in range(L - 1):
            R[i] = R[i + 1]
        R[L - 1] = fb
        print(f"Step {j+1}: FB={fb}, Output={ks[-1]}, Register={R}")
        j += 1

    print(f"\nFinal Keystream: {' '.join(map(str, ks))}")
    return ks

if __name__ == "__main__":
    lfsr_simple()