a = float(input("Zadej první číslo: "))
operace = input("Zadej operaci (+ nebo -): ")
b = float(input("Zadej druhé číslo: "))

if operace == "+":
    print(f"Výsledek: {a + b}")
elif operace == "-":
    print(f"Výsledek: {a - b}")
else:
    print("Neznámá operace!")
