saldo = 1000
print("bienvenido a su banco")
#usamos un bucle while para el menu
while True:
    print("seleccione una opcion")
    print("1 ver saldo")
    print("2 depositar")
    print("3 retirar")
    print("4 salir")
    #le pedimos al cliente una opcion
    #inicia el bucle hasta que el cliente selecione 4 (salir)
    opcion = int(input("opcion: "))
    if opcion == 1:
        print(saldo)
    elif opcion == 2:
        cantidad = int(input("cuanto desea depositar?"))
        saldo = saldo + cantidad
        print(f"su saldo ahora es de: {saldo}")
    elif opcion == 3:
        cantidad = int(input("caunto desea retirar?"))
        if cantidad <= saldo:
            saldo = saldo - cantidad
            print(f"usted acaba de retirar:{cantidad}")
            print(f"ahora su saldo es de:{saldo}")
        else:
            print("fondo insuficiente")
    elif opcion == 4:
        print("gracias por usar el cajero")
        break
    
#use variable, ciclo while, decisiones if, salida break