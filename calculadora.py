# ============================================
#        CALCULADORA SIMPLE EN PYTHON
# ============================================

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Error: No se puede dividir entre cero"
    return a / b

def calculadora():
    print("==============================")
    print("      CALCULADORA SIMPLE      ")
    print("==============================")
    print("Operaciones disponibles:")
    print("  1. Sumar")
    print("  2. Restar")
    print("  3. Multiplicar")
    print("  4. Dividir")
    print("  5. Salir")
    print("==============================")

    while True:
        opcion = input("\nElige una opcion (1-5): ")

        if opcion == "5":
            print("\nHasta luego!")
            break

        if opcion not in ["1", "2", "3", "4"]:
            print("Opcion no valida. Intenta de nuevo.")
            continue

        
        num1 = float(input("Ingresa el primer numero: "))
        num2 = float(input("Ingresa el segundo numero: "))
        

        if opcion == "1":
            resultado = sumar(num1, num2)
            simbolo = "+"
        elif opcion == "2":
            resultado = restar(num1, num2)
            simbolo = "-"
        elif opcion == "3":
            resultado = multiplicar(num1, num2)
            simbolo = "x"
        elif opcion == "4":
            resultado = dividir(num1, num2)
            simbolo = "/"

        print(f"\nResultado: {num1} {simbolo} {num2} = {resultado}")

# Ejecutar la calculadora
calculadora()