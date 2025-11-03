from lexer import lexer
import sys

# Verificar si se pasó un argumento
if len(sys.argv) < 2:
    sys.stdout.write("Uso: python3 main.py <archivo>\n")
    sys.exit(1)

filename = sys.argv[1]

# Intentar abrir el archivo, si no existe pedir otro nombre
while True:
    try:
        with open(filename, "r") as f:
            data = f.read()
        break
    except FileNotFoundError:
        sys.stdout.write(f"El archivo '{filename}' no existe. Ingrese otro nombre de archivo: ")
        filename = input().strip()

lexer.input(data)

# Identifica tokens en la entrada
print("Token - Lexema - Linea")
while True:
    tok = lexer.lexer.token()
    if not tok:
        break
    print(f"({tok.type}, {tok.value}, {tok.lineno})")
