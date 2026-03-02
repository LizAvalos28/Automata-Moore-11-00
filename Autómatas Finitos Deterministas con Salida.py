def automata_moore(cadena):
    estado = "q0"
    salida = ""

    for simbolo in cadena:
        
        if estado == "q0":
            if simbolo == "0":
                estado = "q0"
                salida += "0"
            elif simbolo == "1":
                estado = "q1"
        
        elif estado == "q1":
            if simbolo == "0":
                estado = "q0"
                salida += "0"
            elif simbolo == "1":
                estado = "q2"
                salida += "00"
        
        elif estado == "q2":
            if simbolo == "0":
                estado = "q0"
            elif simbolo == "1":
                estado = "q1"

    return salida


# 🔁 Bucle para repetir
while True:
    cadena = input("\nIngresa la cadena de 0 y 1 (o escribe salir): ")
    
    if cadena.lower() == "salir":
        print("Programa terminado.")
        break
    
    resultado = automata_moore(cadena)
    print("Salida:", resultado)
