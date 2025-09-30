#Creando variables y ciclos en python
menuOpciones=0

#pasos para crear una lista
#1. se crea la variable y se iguala a corchetes

while menuOpciones != 5:
    print("Bienvenidos a bodegas juanfe")
    print("****************************")

    print("1. Digita 1 para agregarun producto a la bodega")
    print("2. Digita 2 para ver todos los productos de la bodega")
    print("3. Digita 3 para calcular el costo total de la bodega1") 
    


    menuOpciones = int(input("\Digita una opcion:"))

    if menuOpciones == 1: 
        print("🧾comenzaremos a registrar un producto: \n")

        #Un producto es un diccionario (objeto)
        #Pasos para crear un diccionario
        #1. Creamos la variable utilizando llaves
        diccionarioproducto={}
        #2. Agregamos valores y llaves al diccionario
        diccionarioproducto["id"]=int(input("Digita el id del producto:"))
        diccionarioproducto["nombre"]=input("Digita el nombre del producto:")
        diccionarioproducto["descripcion"]=input("Digita la descripcion del producto:")
        diccionarioproducto["precioUnitario"]=int(input("Digita el precio unitario del producto:"))
        diccionarioproducto["cantidadBodega"]=int(input("Digita la cantidad del producto en bodega:"))
        diccionarioproducto["fotografia"]=input("Digita la fotografia del producto:")
        diccionarioproducto["marca"]=input("Digita la marca del producto:")
        #3. agregando un diccionario a una lista
        listaProducto.append(diccionarioproducto)
        print("\n Exito agregando el producto 😎 \n")
        
        
    elif menuOpciones ==2:
        print("🖥️revisaremos nuestros inventarios: \n")
    elif menuOpciones == 3:
        print("📠estamos calculando: \n")
    else:
        print("🚫aun no contamos con esta opcion... \n")