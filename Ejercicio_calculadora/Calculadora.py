# MI primer programa

operador_uno = float(input("Ingresar nº 1: "))
operador_dos = float(input("Ingresa nº 2: "))

operacion = input("Elige una operación (+, -, *, /): ")

if operacion == "+":
    operacion = operador_uno + operador_dos
    print(f"El resultado de la suma es: {operacion}")

elif operacion == "-":
    operacion = operador_uno - operador_dos
    print(f"El resultado de la resta es: {operacion}")

elif operacion == "*":
    operacion = operador_uno * operador_dos
    print(f"El resultado de la multiplicación es: {operacion}")

elif operacion == "/":
    if operacion == operador_uno / operador_dos:
        print(f"El resultado de la división es: {operacion}")
    else:
        print("Error: no se puede dividir entre cero.")

else:
    print("Operación no válida")
