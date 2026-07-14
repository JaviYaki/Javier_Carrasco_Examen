import os
os.system("cls")

productos = {
    'M001': ['Alimento Premium', 'comida', 'DogPlus', 10, True, False],
    'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8, False, False],
    'M003': ['Snack Dental', 'snack', 'BiteJoy', 1, True, True],
    'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
    'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
    'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2, False, False],
} 

stock = {
    'M001': [32990, 12],
    'M002': [9990, 0],
    'M003': [5490, 25],
    'M004': [7990, 5],
    'M005': [11990, 7],
    'M006': [24990, 3],
}

def menu():
    os.system("cls")
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de productos por rango de precio")
    print("3. Actualizar precio de producto")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    print("=====================================")

def seleccionar_opcion():
    try:
        opcion = int(input("Seleccione una opcion: "))
        if opcion not in (1,2,3,4,5,6):
            print("Opcion no valida")
            input("Presione enter para continuar")
            return seleccionar_opcion()
        return opcion
    except:
        error_numerico()
        return seleccionar_opcion()
    
def error_numerico():
    print("Ingrese un numero")
    input("Presione enter")

#caso 1 funcionando
def unidades_categoria(categoria):
    categoria = categoria.lower()
    total = 0
    for codigo in productos:
        datos_categoria = productos[codigo]
        tipo_categoria= datos_categoria[1].lower()
        if tipo_categoria == categoria:
            ejemplares = stock[codigo][1]
            total = total + ejemplares

    print(f"Unidades por categoria {categoria}, {total}")
    input("Presione enter para continuar")

#caso 2
def opcion_busqueda_productos():
    p_min, p_max= validar_rango_precio()
    busqueda_precio(p_min,p_max)
#funcionando
def validar_rango_precio():
    try:
        p_min = int(input("Ingrese el valor minimo a buscar: "))
        p_max = int(input("Ingrese el valor maximo a buscar: "))

        if p_min <= 0 or p_max <= 0 or p_min > p_max:
            print("Numeros Invalidos")
            input("Presione enter para continuar")
            return validar_rango_precio()
        return p_min, p_max
    except:
        error_numerico()
        return validar_rango_precio()
    
def busqueda_precio(p_min, p_max):
    os.system("cls")
    resultados = []
    for codigo in stock:
        precio = stock[codigo][0]
        disponible = stock[codigo][1]
        if precio > p_min and precio < p_max and disponible !=0:
            nombre = productos[codigo][0]
            resultados.append(nombre + "--" + codigo)

    resultados.sort()

    if len(resultados) == 0:
        print("No hay productos en ese rango de precio")
        input("presione enter para continuar")
    else:
        for item in resultados:
            print(item)

    input("presione enter para continuar")

# caso 3 (funcionando)
def opcion_actualizar_precio():
    seguir = "s"
    while seguir == "s":
        codigo = input("Ingrese el codigo del producto a actualizar: ")
        nuevo_precio = validar_precio()
        resultados = actualizar_precio(codigo,nuevo_precio)
        if resultados == True:
            print("Precio actualizado")
        else:
            print("El codigo no existe")

        seguir = input("Desea actualizar otro precio (s/n): ")

def actualizar_precio(codigo,nuevo_precio):
    codigo = codigo.upper()
    if codigo in stock:
        stock[codigo][0] = nuevo_precio
        return True
    else:
        return False


#opcion 4 
def agregar_productos():
    os.system("cls")
    codigo = validar_codigo()
    nombre = validar_nombre()
    categoria = validar_categoria()
    marca = validar_marca()
    peso_kg = validar_peso()
    es_importado = validar_importado()
    es_cachorro = validar_cachorro()
    precio = validar_precio()
    unidades = validar_unidades()

    productos[codigo] = [nombre,categoria,marca,peso_kg,es_importado,es_cachorro]
    stock[codigo] = [precio, unidades]

    print("Producto agregado correctamente")
    input("Presione enter para continuar")

def validar_nombre():
    nombre = input("Ingrese el nombre del producto: ")
    if nombre.strip() == "":
        print("El campo no puede quedar vacio")
        input("Presione enter para continuar")
        return validar_nombre()
    return nombre

def validar_codigo():
    codigo = input("Ingrese el codigo: ").upper()
    if codigo.strip() == "":
        print("El campo no puede quedar vacio")
        input("Presione enter para continuar")
        return validar_codigo
    return codigo


def validar_categoria():
    categoria = input("Ingrese la categoria: ")
    if categoria.strip() == "":
        print("El campo no puede estar vacio")
        input("Presione enter para continuar")
        return validar_categoria()
    return categoria

def validar_marca():
    marca = input("Ingrese la marca del producto: ")
    if marca.strip() == "":
        print("El campo no puede estar vacio")
        input("Presione enter para continuar")
        return validar_marca()
    return marca

def validar_peso():
    try:
        peso = float(input("Ingrese el peso del producto: "))
        if peso < 0:
            print("El numero tiene que ser mayor a 0 o decimal")
            input("Presione enter para continuar")
            return validar_peso()
        return peso
    except:
        error_numerico()
        return validar_peso()
    
def validar_importado():
    importado = input("El producto es importado (s/n): ")
    if importado != "s" and importado != "n":
        print("Debe ingresar (s/n)")
        input("presione enter para continuar")
        return validar_importado()
    return importado == "s"

def validar_cachorro():
    cachorro = input("El producto es para cachorro (s/n): ")
    if cachorro != "s" and cachorro != "n":
        print("Debe ingresar s/n")
        input("Presione enter para continuar")
        return validar_cachorro()
    return cachorro == "s"

def validar_precio():
    try:
        precio = int(input("Ingrese el precio: "))
        if precio < 0:
            print("El precio tiene que ser un numero entero mayor que cero")
            input("Presione enter para continuar")
            return validar_precio()
        return precio
    except:
        error_numerico()
        return validar_precio()
    
def validar_unidades():
    try:
        unidades = int(input("Ingrese la cantidad de unidades: "))
        if unidades <= 0:
            print("Ingrese un numero entero mayor o igual a cero")
            input("Presione enter para continuar")
            return validar_unidades()
        return unidades
    except:
        error_numerico()
        return validar_unidades()
    
def eliminar_producto(codigo):
    codigo = codigo.upper()
    if codigo in productos:
        del productos[codigo]
        del stock[codigo]
        return True
    else:
        return False



def main():
    while True:
        menu()
        opcion = seleccionar_opcion()
        match opcion:
            case 1:
                categoria = input("Ingrese la categoria a buscar: ")
                unidades_categoria(categoria)
            case 2:
                opcion_busqueda_productos()
            case 3:
                opcion_actualizar_precio()
            case 4:
                agregar_productos()
            case 5:
                os.system("cls")
                codigo = input("Ingrese el codigo del producto a eliminar: ")
                resultados = eliminar_producto(codigo)
                if resultados == True:
                    print("Producto eliminado")
                else:
                    print("El codigo no existe")
                input("Presione enter para continuar")
            case 6:
                print("Programa finalizado")
                return
main()
