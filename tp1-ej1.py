while True:
    nombre = input("Ingrese el nombre del cliente: ")
    if nombre.isalpha():
        print("Nombre: ", nombre)
        break
        
    else:
        print("Error: el nombre solo debe contener letras.")
        

while True:
    cantidad = input("Ingrese la cantidad de productos: ")
    if cantidad.isdigit() and int(cantidad) > 0:
        cantidad = int(cantidad)
        print("Cantidad de productos: ",cantidad)
        break
    else:
        print("La cantidad debe ser mayor a 0 y deben ser solo numeros enteros")    

precio_unidad = 0
total_sin_descuento = 0
total_con_descuento = 0

for i in range(1, cantidad + 1):
    while True:
        precio_unidad = input(f"Ingrese el precio del producto {i}: ")
        if precio_unidad.isdigit():
            precio_int = int(precio_unidad) 
            break            

        else:
            print("El precio debe ser mayor a 0 y deben ser solo numeros enteros")

    while True:
        descuento = input("¿Tiene descuento? (S/N): ").lower()
        if descuento in ["s", "n"]:
            break
        else:
            print("Error: debe ingresar 'S' o 'N'.")

    total_sin_descuento += int(precio_unidad)

    if descuento == "s":
        precio = int(precio_unidad) - int(precio_unidad) * 0.10  # aplicar 10% de descuento
        
    else:
        precio = int(precio_unidad)
          

    total_con_descuento += precio

    print(f"Precio final del producto {i}: {precio}")        
    

ahorro_total = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad

print(f"Total sin descuentos: {total_sin_descuento:.2f}") #:.2f muestra solo 2 decimales
print(f"Total con descuentos: {total_con_descuento:.2f}")
print(f"Ahorro total: {ahorro_total:.2f}")
print(f"Promedio por producto: {promedio:.2f}")