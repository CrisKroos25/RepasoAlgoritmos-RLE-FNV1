import math

# --------------------------
# Algoritmo de hash FNV-1a
# --------------------------
def fnv1a(texto):
    h = 2166136261  # Se inicializa un valor hash con un valor base, evita patrones.
    for c in texto:  # Se recorren los caracteres del texto de entrada.
        h ^= ord(c)  # Se realiza una operación XOR (codifica a unicode el caracter), devuelve un valor unico en cada caracter.
        h *= 16777619  # Se multiplica el hash actual por una constante prima FNV. Ayuda a evitar colisiones.
        h &= 0xffffffff  # Hace que no supere los 32 bits (4294967295 en decimal)
    return hex(h)

# --------------------------
# Algoritmo de compresion RLE
# --------------------------
def comprimir_rle(secuencia):
    comprimidos = []
    actual = secuencia[0]
    conteo = 1
    for pixel in secuencia[1:]:
        if pixel == actual:
            conteo += 1
        else:
            comprimidos.append((actual, conteo))
            actual = pixel
            conteo = 1
    comprimidos.append((actual, conteo))
    return comprimidos

def calcular_bits_rle(runs):
    max_run = max(conteo for _, conteo in runs)
    bits_contador = math.ceil(math.log2(max_run + 1))
    bits_totales = len(runs) * (8 + bits_contador)
    return bits_totales, bits_contador, max_run

while True:
    print("1. Calcular hash (fnv-1): ")
    print("2. Comprimir mensaje (RLE): ")
    print("3. Salir")
    opcion = input("Seleccione una opcion: ")

    match opcion:
        case "1":
            texto = input("Ingresa el mensaje: ")
            hash = fnv1a(texto)
            print(f"El hash generado fue: {hash}")

        case "2":
            mensaje = input("Ingresa el mensaje: ")
            original_tamano = len(mensaje)

            runs_totales = comprimir_rle(mensaje)
            comprimido_tamano = len(runs_totales)

            bits_global, bits_c_global, max_run_global = calcular_bits_rle(runs_totales)

            if original_tamano == 0:
                porcentaje = 0
            else:
                porcentaje = (1 - (bits_global / (original_tamano * 8))) * 100

            print(f"\nmax_run={max_run_global}, bits_contador={bits_c_global}, bits_totales={bits_global}")
            print("Texto original:", mensaje)
            print("Comprimido RLE:", runs_totales)
            print("Tamaño original:", original_tamano, "caracteres")
            print("Tamaño comprimido:", comprimido_tamano, "caracteres")
            print(f"Compresión lograda: {porcentaje:.2f}%\n")

        case "3":
            break

