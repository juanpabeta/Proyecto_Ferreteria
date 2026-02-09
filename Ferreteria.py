import os
import sys

productos={
    
    "martillo":{
        "codigo":1,
        "precio":15000,
        "unidades":20},
    
    "destornillador":{
        "codigo":2,
        "precio":10000,
        "unidades": 26},
    
    "taladro":{
        "codigo":3,
        "precio":120000,
        "unidades":150},
    
    "almadana":{
        "codigo":4,
        "precio":26000,
        "unidades":15},

}

def limpiar_pantalla():
    
    os.system('cls' if os.name == 'nt' else 'clear')

def mostrar_productos():
    print("\n\033[95m ---- 📋 Mostrar productos \033[0m ---- \n")
    print("╔══════════════════════════════════════════════╗")
    print("║              LISTA DE PRODUCTOS              ║")
    print("╠══════════════════════════════════════════════╣")
    print("║ Nombre         │ Código │ Precio  │ Unidades ║")
    print("╠══════════════════════════════════════════════╣")

    for nombre, datos in productos.items():
        print(
            f"║ {nombre:<14} │ "
            f"{datos['codigo']:<6} │ "
            f"${datos['precio']:<6} │ "
            f"{datos['unidades']:<9}║"
    )

    print("╚══════════════════════════════════════════════╝")

#Permite agregar productos con su codigo, precio y unidades
def agregar_productos():
    print("\n\033[91m ---- ➕ Agregar productos \033[0m ---- \n")
    nombre = input("Nombre del producto: ").lower()
    
    try:
        codigo = int(input("Código del producto: "))
        precio = int(input("Precio del producto: "))
        unidades = int(input("Unidades en stock: "))
    except ValueError:
        print("\n \033[91m ❌ Error: El precio, código y las unidades deben ser números \033[0m")
        return
    
        
    for datos in productos.values():
        if datos['codigo'] == codigo:
            print("\n\033[91m ❌ Este código ya existe \033[0m")
            return
        
    if nombre in productos:
        print("\n\033[91m ❌ El producto ya existe \033[0m")
        return    

    productos[nombre] = {
        "codigo": codigo,
        "precio": precio,
        "unidades": unidades
    }
    

    print("\033[92m✅ Producto agregado correctamente \033[0m")


def mostrar_producto(nombre, datos):
    print("\n╔══════════════════════════════╗")
    print("║       DETALLE PRODUCTO       ║")
    print("╠══════════════════════════════╣")
    print(f"║ Nombre   : {nombre:<18}║")
    print(f"║ Código   : {datos['codigo']:<18}║")
    print(f"║ Precio   : ${datos['precio']:<17}║")
    print(f"║ Unidades : {datos['unidades']:<18}║")
    print("╚══════════════════════════════╝")

def obtener_producto():
    print("Buscar el producto por: ")
    print("1.Nombre")
    print("2.Código")

    try:
        opcion = int(input("Elija una opción: ").strip())
    except ValueError:
        print("\n \033[91m ❌ Debes ingresar un número \033[0m")
        return None,None
    
    if opcion == 1:
        nombre = input("Nombre del producto: ").strip().lower()
        if nombre in productos:
            return nombre,productos[nombre]            
        
    elif opcion == 2:   
            try: 
                codigo = int(input("Código del producto: "))                  
            except ValueError:
                print("\n \033[91m ❌ El código debe ser un número \033[0m ")
                return None,None
                
            for nombre,datos in productos.items():
                if datos['codigo'] == codigo:
                    return nombre,datos
                                
    else:
        print("\n\033[91m❌opción no válida \033[0m")   
    
    return None,None
    
def buscar_producto():
    print("\n\033[31m ---- 🔍 Consultar productos \033[0m ---- \n")
    nombre, producto = obtener_producto()

    if producto is None:
        print("\n \033[91m❌ Producto no encontrado \033[0m") 
        return

    print("\n\033[92m ✅ Producto encontrado \033[0m")
    mostrar_producto(nombre, producto)

def unidades_disponibles(nombre,datos):
    print("\n╔══════════════════════════════╗")
    print("║      UNIDADES DISPONIBLES    ║")
    print("╠══════════════════════════════╣")
    print(f"║ Producto : {nombre :<18}║")
    print(f"║ Código : {datos['codigo']:<19} ║ ")
    print(f"║ Unidades : {datos['unidades']:<17} ║")
    print("╚══════════════════════════════╝")


def consultar_unidades():       
    print("\n\033[34m ---- 📦 Consultar unidades \033[0m ---- \n")
    
    nombre, producto = obtener_producto()
    
    if producto is None:
        print("\n \033[91m❌ Producto no encontrado \033[0m") 
        return
    
    unidades_disponibles(nombre,producto)           


def modificar_producto():
    print("\n\033[36m ---- ✏️ Modificar productos \033[0m ---- \n")
    nombre,producto = obtener_producto()
    
    if producto is None:
        print("\n \033[91m❌ Producto no encontrado \033[0m") 
        return

    print("\n\033[92m✅ Producto encontrado  \033[0m")
    mostrar_producto(nombre,producto)

    print("\n¿Qué desea modificar?")
    print("1.Precio")
    print("2.Unidades")

    opcion = int(input("Seleccione una opción: "))

    if opcion == 1:
        nuevo_precio = int(input("Nuevo precio: "))
        
        producto['precio'] = nuevo_precio
        print("\033[92m✅ Precio actualizado \033[0m")        

    elif opcion == 2:
        nuevas_unidades = int(input("Nuevas unidades: "))
        
        producto['unidades'] = nuevas_unidades
        print("\033[92m ✅ Unidades actualizadas \033[0m")
        

    else:
        print("\033[31m ❌ Opción inválida \033[0m")

def eliminar_producto():
    print("\n\033[36m ---- 🗑️ Eliminar Productos \033[0m ---- \n")
    nombre,producto = obtener_producto()
        
    if producto is None:
        print("\n \033[91m ❌ Producto no encontrado \033[0m") 
        return

    print("\n\033[92m ✅ Producto encontrado \033[0m")
    mostrar_producto(nombre, producto)

    confirmar = input("¿Estás seguro que quieres eliminar el producto?(s/n): ").strip().lower()
    
    if confirmar == "s":
        productos.pop(nombre)
        print("\n \033[92m ✅ Producto eliminado \033[0m")
    else:
        print("\n \033[91m ❌ Eliminación cancelada\033[0m")


ventas = []                

def registrar_venta():    
    print("\n\033[96m ---- 🛒 Registrar Ventas \033[0m ---- \n")
    nombre,producto = obtener_producto()

    if producto is None:
        print("\n \033[91m ❌ Producto no encontrado \033[0m") 
        return

    print("\n\033[92m ✅ Producto encontrado \033[0m")
    mostrar_producto(nombre, producto)
    
    cantidad = int(input("Ingrese la cantidad de productos que se van a vender: "))
    
    if cantidad <= 0:
        print(" \n \033[91m❌La cantidad debe ser un numero positivo \033[0m")
        return
    
    if cantidad > producto['unidades']:
        print(" \n \033[91m❌ No hay suficiente unidades en Stock de este producto \033[0m")
        return
    
    venta = {
        "nombre": nombre,
        "codigo": producto['codigo'],
        "cantidad": cantidad,
        "precio_unitario": producto['precio'],
        "total": cantidad * producto['precio'] 
    }
    
    ventas.append(venta)
    for item in ventas:
        print(f" \n \033[92m 🛒 Agregado al carrito: \033[0m ${item['total']:,.0f}")
    


def productos_vendidos():    
    if not ventas:
        print("\n \033[92m ❌ No hay productos vendidos \n \033[0m")
    else:
        
        print("="*40 )
        print("     FERRETERÍA 'MAXIHOME'")
        print("-"*40 )
        print("      FACTURA DE VENTA")
        print("="*40)
        total = 0
        print(f"{'CANT':<5} {'ARTICULO':<20} {'UNIT':<8} {'SUBTOTAL':<10}")
        print("-" * 45)
        for item in ventas:
            print(f"{item['cantidad']:<5} {item['nombre']:<20} ${item['precio_unitario']:<7,.0f} ${item['total']:<9,.0f}")
            total += item['total']
        print("-" * 45)
        print(f"TOTAL A PAGAR: ${total:,.0f}")
        print("="*40)
        
        confirmacion = input("\n¿Confirmar pago y cerrar venta? (s/n): ").lower() 
        if confirmacion == "s":
            for item in ventas:
                productos[item['nombre']]['unidades'] -= item['cantidad'] 

            ventas.clear()
            print(" \n \033[92m✅ Venta finalizada. Gracias por su compra. \033[0m")
            
        else:
            print("\n \033[91m❌ Venta fallida \033[0m")
            

def main():
    while True:
        print("\n╔══════════════════════════════════════╗")
        print("║  SISTEMA DE GESTIÓN DE PRODUCTOS     ║")
        print("╠══════════════════════════════════════╣")
        print("║ 1. 📋 Mostrar productos              ║")
        print("║ 2. 🔍 Consultar producto             ║")
        print("║ 3. 📦 Consultar unidades             ║")
        print("║ 4. ➕ Agregar producto               ║")
        print("║ 5. ✏️  Modificar producto             ║")
        print("║ 6. 🗑️  Eliminar producto              ║")
        print("║ 7. 🛒 Registrar venta                ║")
        print("║ 8. 🧾 Ver productos vendidos         ║")
        print("║ 0. 🚪 Salir                          ║")
        print("╚══════════════════════════════════════╝")


    
        opcion = int(input("Ingrese una opción: "))

        match opcion:
            case 1:
                mostrar_productos()
            case 2:
                buscar_producto()
            case 3:
                consultar_unidades()
            case 4:
                agregar_productos()
            case 5:
                modificar_producto()
            case 6:
                eliminar_producto()
            case 7:
                registrar_venta()
            case 8:
                productos_vendidos()
            case 0:
                print(" \n \n \033[92m👋 Gracias por usar nuestro software \n \033[0m")
                break
            case _:
                    print("\n \033[91m Opción inválida \033[0m")

        input("\n[Presione ENTER para continuar...]")
        limpiar_pantalla()

if __name__ == "__main__":
    if sys.version_info < (3, 10):
        print("Error: Se requiere Python 3.10 o superior para ejecutar este programa.")
    else:
        main()