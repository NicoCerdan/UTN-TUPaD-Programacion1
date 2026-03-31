usuario_correcto = "alumno"
clave_correcta = "python123"

for i in range(3):
    nombre = input("Ingrese el nombre del cliente: ").strip()
    
    contrasenia = input("Ingrese una contraseña: ").strip()
    
    if nombre == usuario_correcto and contrasenia == clave_correcta:
        while True:
            print("1. Ver estado de inscripción")
            print("2. Cambiar clave")
            print("3. Mostrar mensaje motivacional")
            print("4. Salir")

            opcion = input("Elija una opción (1-4): ")
            if not opcion.isdigit():
                print("Debe ingresar un numero")
                continue
            
                

            opcion = int(opcion)   

            if opcion < 0 or opcion > 5:
                print("El número ingresado es incorrecto")
                continue

            #else:
                #print("el numero ingresado es incorrecto")

            match opcion:
                case 1:
                    print("Estado de inscripción: Inscripto")

                case 2:
                    nueva = input("Ingrese nueva clave (mínimo 6 caracteres): ")
                    confirmacion = input("Confirme la nueva clave: ")
                    if len(nueva) < 6:
                        print("Error: La clave debe tener al menos 6 caracteres.")
                    elif nueva != confirmacion:
                        print("Error: Las claves no coinciden.")
                    else:
                        clave_correcta = nueva
                        print("Clave cambiada con éxito.")

                case 3:
                    print("¡Dale vos podes!!!")

                case 4:
                    print("Saliendo del programa... Saludos!")
                    break             

    else:
        print(f"Error: Usuario o clave incorrectos. Intento {i+1}")

print(f"{nombre} tu cuenta ha sido bloqueada")