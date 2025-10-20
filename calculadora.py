import math  # Para usar la función sqrt()

print("=== Calculadora de Números ===")

# Pedir los números al usuario
num1 = float(input("Ingresa el primer número: "))
num2 = float(input("Ingresa el segundo número: "))

# Mostrar el menú de operaciones
print("\nSelecciona una operación:")
print("1. Suma")
print("2. Resta")
print("3. Multiplicación")
print("4. División")
print("5. Módulo (resto)")
print("6. Potencia")
print("7. Raíz cuadrada")

# Leer la opción del usuario
opcion = input("Elige una opción (1-7): ")

# Realizar la operación seleccionada
if opcion == "1":
    resultado = num1 + num2
    print("La suma es:", resultado)

elif opcion == "2":
    resultado = num1 - num2
    print("La resta es:", resultado)

elif opcion == "3":
    resultado = num1 * num2
    print("La multiplicación es:", resultado)

elif opcion == "4":
    if num2 != 0:
        resultado = num1 / num2
        print("La división es:", resultado)
    else:
        print("Error: no se puede dividir entre cero.")

elif opcion == "5":
    if num2 != 0:
        resultado = num1 % num2
        print("El módulo o resto es:", resultado)
    else:
        print("Error: no se puede dividir entre cero.")

elif opcion == "6":
    resultado = num1 ** num2
    print("La potencia es:", resultado)

elif opcion == "7":
    # Preguntar de cuál número calcular la raíz
    print("¿De cuál número deseas calcular la raíz cuadrada?")
    print("1. Del primer número")
    print("2. Del segundo número")
    eleccion = input("Elige una opción (1 o 2): ")

    if eleccion == "1":
        if num1 >= 0:
            resultado = math.sqrt(num1)
            print("La raíz cuadrada del primer número es:", resultado)
        else:
            print("Error: no se puede calcular la raíz de un número negativo.")
    elif eleccion == "2":
        if num2 >= 0:
            resultado = math.sqrt(num2)
            print("La raíz cuadrada del segundo número es:", resultado)
        else:
            print("Error: no se puede calcular la raíz de un número negativo.")
    else:
        print("Opción inválida para la raíz cuadrada.")

else:
    print("Opción no válida. Intenta nuevamente.")

print("\n=== Fin del programa ===")
