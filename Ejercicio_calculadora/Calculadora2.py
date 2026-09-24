
def pedir_datos():
    operacion_valida = ["+", "-", "*", "/"]

#Primer número
    while True:
        try:
            operador_uno = float(input("Ingresar el primer número: "));
            break
        except ValueError:
            print("Error: no has introducido un número entero. Intentalo otra vez.")


#Operación
    while True:
        operacion = input("Elige una operación (+, -, *, /): ")
        if(operacion in operacion_valida):
            break
        print("Error: no se puede hacer esa operación.")


#Segundo número
    while True:
        try:
            operador_dos = float(input("Introduce el segundo número :"))
            break
        except ValueError:
            print("Error: no has introducido un número entero. Intentalo otra vez.")


    return(operador_uno, operador_dos, operacion)


def calcular(operador_uno, operador_dos, operacion):
    if operacion == "+":
        print(f"El resultado de la suma es: {operador_uno + operador_dos}")

    elif operacion == "-":
        print(f"El resultado de la resta es: {operador_uno - operador_dos}")

    elif operacion == "*":
        print(f"El resultado de la multiplicación es: {operador_uno * operador_dos}")

    elif operacion == "/":
        try:
            return operador_uno/ operador_dos
        except ZeroDivisionError:
            print("ERROR: no es posible dividir entre cero")        


def main():
    """Función principal: pide datos, calcula y muestra el resultado"""
operador_uno, operacion, operador_dos = pedir_datos()
resultado = calcular(operador_uno, operador_dos, operacion)

if resultado is not None:
    print(f"{operador_uno}{operacion}{operador_dos} = {resultado}")

if __name__ == "__main__":
    main()