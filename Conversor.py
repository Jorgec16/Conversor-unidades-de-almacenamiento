cantidad = float(input("Dime tu cantidad:"))
origen = int (input("De que unida es:" \
"1 Terabytes." \
"2 Gigabytes." \
"3 Megabytes." \
"4 Kilobytes." \
"5 Bytes."))

destino = int(input("A que unidad deseas convertir:" \
"1 Terabytes." \
"2 Gigabytes." \
"3 Megabytes." \
"4 Kilobytes." \
"5 Bytes."))
"""operacion"""
if origen == 1:
    if destino == 2:
        restultado = cantidad * 1024
        print(f"Tu valor en Gigabytes es: {restultado}")
    elif destino == 3:
        restultado = cantidad *(1024 ** 2)
        print(f"Tu valor en Megabytes es: {restultado}")
    elif destino == 4:
        restultado = cantidad *(1024 ** 3)
        print(f"Tu valor en kilobytes es: {restultado}")
    elif destino == 5:
        restultado = cantidad *(1024 ** 4)
        print(f"Tu valor en bytes es: {restultado}")
if origen == 2:
    if destino == 1:
        restultado = cantidad / 1024 
        print(f"Tu valor en terabyte es: {restultado}")
    elif destino == 3:
        restultado = cantidad * 1024
        print(f"tu valor en megabyte es: {restultado}")
    elif destino == 4:
        restultado = cantidad * (1024 ** 2)
        print(f"tu valor en kilobytes es: {restultado}")
    elif destino == 5:
        restultado = cantidad * (1024 ** 3)
        print(f"tu valor en bytes es: {restultado}")
if origen == 3:
    if destino == 1:
        restultado = cantidad / 1048576
        print(f"Tu valor en terabyte es: {restultado}")
    elif destino == 2:
        restultado = cantidad / 1024
        print(f"tu valor en gigabyte es: {restultado}")
    elif destino == 4:
        restultado = cantidad * 1024
        print(f"tu valor en kilobytes es: {restultado}")
    elif destino == 5:
        restultado = cantidad * (1024 ** 2)
        print(f"tu valor en bytes es: {restultado}")
if origen == 4:
    if destino == 1:
        restultado = cantidad / (1024 ** 3)
        print(f"Tu valor en terabyte es: {restultado}")
    elif destino == 2:
        restultado = cantidad / (1024 ** 2)
        print(f"tu valor en gigabyte es: {restultado}")
    elif destino == 3:
        restultado = cantidad / 1024
        print(f"tu valor en Megabyte es: {restultado}")
    elif destino == 5:
        restultado = cantidad * 1024
        print(f"tu valor en bytes es: {restultado}")
if origen == 5:
    if destino == 1:
        restultado = cantidad / (1024 ** 4)
        print(f"Tu valor en terabyte es: {restultado}")
    elif destino == 2:
        restultado = cantidad / (1024 ** 3)
        print(f"tu valor en gigabyte es: {restultado}")
    elif destino == 3:
        restultado = cantidad / (1024 ** 2)
        print(f"tu valor en Megabyte es: {restultado}")
    elif destino == 4:
        restultado = cantidad / 1024
        print(f"tu valor en kilobytes es: {restultado}")