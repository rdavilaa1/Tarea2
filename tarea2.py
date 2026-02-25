def convertir_a_binario(n):
    if n == 0:
        return "0"
    if n == 1:
        return "1"
    return convertir_a_binario(n // 2) + str(n % 2)

def contar_digitos(n):
    n = abs(n)
    if n < 10:
        return 1
    else:
        return 1 + contar_digitos(n // 10)

def calcular_raiz_cuadrada(n, i=1):
    if i * i > n:
        return i - 1
    if i * i == n:
        return i
    return calcular_raiz_cuadrada(n, i + 1)

def raiz_cuadrada_entera(n):
    if n < 0:
       print("No se puede calcular la raíz cuadrada de un número negativo")
    return calcular_raiz_cuadrada(n)

valores_romanos = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}

def convertir_a_decimal(romano):
    if romano == "":
        return 0
    if len(romano) > 1 and valores_romanos[romano[0]] < valores_romanos[romano[1]]:
        return -valores_romanos[romano[0]] + convertir_a_decimal(romano[1:])
    else:
        return valores_romanos[romano[0]] + convertir_a_decimal(romano[1:])

def suma_numeros_enteros(n):
    if n == 0:
        return 0
    else:
        return n + suma_numeros_enteros(n - 1)

while True:
    print("\n--- MENÚ ---")
    print("1. Convertir a Binario")
    print("2. Contar Dígitos")
    print("3. Raíz Cuadrada Entera")
    print("4. Convertir a Decimal desde Romano")
    print("5. Suma de Números Enteros")
    print("6. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        numero = input("Ingresa número: ")
        if numero.isdigit():
            numero=int(numero)
            print("Conversión de: ", numero, " es: ", convertir_a_binario(numero))
        else:
            print("Ingresa numero válido")

    elif opcion == "2":
        numero = input("Ingresa número: ")
        if numero.isdigit():
            numero=int(numero)
            print("La cantidad de digitos de: ", numero, " es: ", contar_digitos(numero))

    elif opcion == "3":
       numero = input("Ingresa número: ")
       if numero.isdigit():
           numero=int(numero)
           print("La raíz cuadrada de: ", numero, " es: ", raiz_cuadrada_entera(numero))

    elif opcion == "4":
       romano = input("Ingresa un número romano: ").upper()
       try:
            decimal = convertir_a_decimal(romano)
            print(f"El número romano {romano} en decimal es: {decimal}")
       except KeyError:
                print("Número romano inválido. Usa solo I, V, X, L, C, D, M.")

    elif opcion == "5":
        numero = input("Ingresa un número entero positivo: ")
        if numero.isdigit():
            numero = int(numero)
            print(f"La suma de todos los números desde 0 hasta {numero} es: {suma_numeros_enteros(numero)}")
        else:
            print("Por favor, ingresa un número entero válido.")

    elif opcion == "6":
        print("Saliendo...")
        break

    else:
        print("Opción inválida")
        
    