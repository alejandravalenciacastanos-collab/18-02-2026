edad = int(input("Ingresa tu edad: "))
# Evaluar el precio según la edad
if edad < 12:
    print("Pagas $5")
elif edad >=12 and edad <= 55:
    print("Pagas $10")
elif edad>56:  # mayores de 55
    print("Pagas $7")
else:
    print("Error")