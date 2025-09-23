#Creando variables y ciclos en python
menuOpciones=0

while menuOpciones != 5:
    print("Bienvenidos a bodegas juanfe")
    print("****************************")

    print("1. Digita 1 para agregarun producto a la bodega")
    print("2. Digita 2 para ver todos los productos de la bodega")
    print("3. Digita 3 para calcular el costo total de la bodega1") 
    


    menuOpciones = int(input("\Digita una opcion:"))

    if menuOpciones == 1: 
        print("🧾comenzaremos a registrar un producto: \n")
    elif menuOpciones ==2:
        print("🖥️revisaremos nuestros inventarios: \n")
    elif menuOpciones == 3:
        print("📠estamos calculando: \n")
    else:
        print("aun no contamos con esta opcion... \n")