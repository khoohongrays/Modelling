import csv #Activates CSV module to understand commas and line breaks
elements = {} #Dictionary for elements waiting to be filled by csv data
with open("elements.csv", mode="r", encoding="utf-8") as file:
#"elements.csv" refers to the specific csv
#mode="r" means reader mode, which does not let python interfere with data in csv
#encoding... tells python to read test symbols correctly, without fumbling special characters
    reader = csv.DictReader(file) #reads the first line of csv and treats column titles as dictionary keys
    for row in reader:
        elements[row["Symbol"]] = float(row["Mass"])

m = 0
bracket_list = []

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
                        else:
                            count = int(current_num)
                            m_bracket += count * elements[symbol]
                    elif next_idx < y:
                        count = 1
                        m_bracket += elements[symbol] * count
            factor_num = ""
            if y+1 < len(Compound) and Compound[y+1].isdigit():
                factor_num += Compound[y+1]
                if y+2 < len(Compound) and Compound[y+2].isdigit():
                    factor_num += Compound[y+2]
            else:
                factor_num = 1
            m += m_bracket * int(factor_num)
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