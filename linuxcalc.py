
def calculadora():
    while True:
        print("\n==========================")
        print("      CALCULADORA")
        print("==========================")
        print("1. Sumar")
        print("2. Restar")
        print("3. Multiplicar")
        print("4. Dividir")
        print("5. Salir")

        opcion = input("\nSelecciona una opción: ")

        if opcion == "5":
            print("¡Hasta luego!")
            break

        if opcion not in ["1", "2", "3", "4"]:
            print("Opción no válida.")
            continue

        try:
            num1 = float(input("Introduce el primer número: "))
            num2 = float(input("Introduce el segundo número: "))

            if opcion == "1":
                resultado = num1 + num2
                operacion = "Suma"

            elif opcion == "2":
                resultado = num1 - num2
                operacion = "Resta"

            elif opcion == "3":
                resultado = num1 * num2
                operacion = "Multiplicación"

            elif opcion == "4":
                if num2 == 0:
                    print("Error: no se puede dividir por cero.")
                    continue
                resultado = num1 / num2
                operacion = "División"

            print(f"\n{operacion}: {resultado:g}")

        except ValueError:
            print("Error: introduce números válidos.")


calculadora()
