a = float(input("Zadej první číslo: "))
operace = input("Zadej operaci (+, -, *, /): ")
b = float(input("Zadej druhé číslo: "))

if operace == "+":
    print(f"Výsledek: {a + b}")
elif operace == "-":
    print(f"Výsledek: {a - b}")
elif operace == "*":
    print(f"Výsledek: {a * b}")
elif operace == "/":
    if b == 0:
        print("Chyba: Nulou nelze dělit!")
    else:
        print(f"Výsledek: {a / b}")
else:
    print("Neznámá operace!")
