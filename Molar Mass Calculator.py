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
bracket_list = [0]

try:
    Compound = input("Compound: ")
    for i in range(len(Compound)):
        if Compound[i] == "(":
            x = i
            y = Compound.index(")", i)
            m_bracket = 0
            for k in range(x+1, y):
                if Compound[k].isupper():
                    bracket_list.append(k)
                    current_num = ""
                    if k + 1 < y and Compound[k + 1].islower():
                        symbol = Compound[k] + Compound[k + 1]
                        next_idx = k + 2
                    else:
                        symbol = Compound[k]
                        next_idx = k + 1
                    if next_idx < y and Compound[next_idx].isdigit():
                        current_num += Compound[next_idx]
                        if next_idx + 1 < y and Compound[next_idx + 1].isdigit():
                            current_num += Compound[next_idx + 1]
                            count = int(current_num)
                            m_bracket += count * elements[symbol]
                            if next_idx + 2 == y:
                                if next_idx + 3 < len(Compound) and Compound[next_idx + 3].isdigit():
                                    factor = int(Compound[next_idx + 3])
                                    m += factor * m_bracket
                                else:
                                    factor = 1
                                    m += factor * m_bracket
                        else:
                            count = int(current_num)
                            m_bracket += count * elements[symbol]
                            if next_idx + 1 == y:
                                if next_idx + 2 < len(Compound) and Compound[next_idx + 2].isdigit():
                                    factor = int(Compound[next_idx + 2])
                                    m += factor * m_bracket
                                else:
                                    factor = 1
                                    m += factor * m_bracket
                    elif next_idx < y:
                        count = 1
                        m_bracket += elements[symbol] * count
                    elif Compound[next_idx + 1].isdigit():
                        count = 1
                        factor = int(Compound[next_idx + 1])
                        m_bracket += elements[symbol] * count
                        m += factor * m_bracket
                    else:
                        count = 1
                        factor = 1
                        m_bracket += elements[symbol] * count
                        m += factor * elements[symbol]
        elif Compound[i].isupper():
            current_num = ""
            if "(" in Compound:
                if i in bracket_list:
                    m += 0
                else:
                    if i+1 < len(Compound) and Compound[i+1].islower():
                        symbol = Compound[i] + Compound[i+1]
                        next_idx = i+2
                    else:
                        symbol = Compound[i]
                        next_idx = i+1
                    if next_idx < len(Compound) and Compound[next_idx].isdigit():
                        current_num += Compound[next_idx]
                        if next_idx + 1 < len(Compound) and Compound[next_idx + 1].isdigit():
                            current_num += Compound[next_idx + 1]
                            count = int(current_num)
                        else:
                            count = int(current_num)
                    else:
                        count = 1
                    m += elements[symbol] * count
            else:
                if i+1 < len(Compound) and Compound[i+1].islower():
                    symbol = Compound[i] + Compound[i+1]
                    next_idx = i+2
                else:
                    symbol = Compound[i]
                    next_idx = i+1
                if next_idx < len(Compound) and Compound[next_idx].isdigit():
                    current_num += Compound[next_idx]
                    if next_idx + 1 < len(Compound) and Compound[next_idx + 1].isdigit():
                        current_num += Compound[next_idx + 1]
                        count = int(current_num)
                    else:
                        count = int(current_num)
                else:
                    count = 1
                m += elements[symbol] * count
except KeyError:
    print(f"Unknown Element: {symbol}")
print(f"Molar Mass = {m:.2f}")
if m == 0:
    print("Invalid Compound")