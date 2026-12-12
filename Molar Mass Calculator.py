elements = {
    "H": 1.0,
    "Li": 6.9,
    "C": 12.0,
    "N": 14.0,
    "O": 16.0,
    "F": 19.0,
    "Na": 23.0,
    "Mg": 24.3,
    "Al": 27.0,
    "S": 32.1,
    "Cl": 35.5,
    "K": 39.1,
    "Ca": 40.1,
}
m = 0
Compound = input("Compound: ")
for i in range(len(Compound)):
    if Compound[i].isupper():
        if i+1 < len(Compound) and Compound[i+1].islower():
            symbol = Compound[i] + Compound[i+1]
            next_idx = i+2
        else:
            symbol = Compound[i]
            next_idx = i+1
        if next_idx < len(Compound) and Compound[next_idx].isdigit():
            count = int(Compound[next_idx])
        else:
            count = 1
        m += elements[symbol] * count
print(f"Molar Mass = {m:.2f}")