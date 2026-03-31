lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

contador_lunes = 0
contador_martes = 0



while True:
    operador = input("Ingrese el nombre del operador: ").strip()
    if operador.isalpha():
        print(f"Ingreso válido {operador}")

        print("1. Reservar Turno")
        print("2. Cancelar Turno")
        print("3. Ver Agenda del dia")
        print("4. Ver Resumen General")
        print("5. Cerrar Sistema")

        opcion = input("Elija una opción (1-5): ")
        if not opcion.isdigit():
            print("Debe ingresar un numero")
            continue
            
                

        opcion = int(opcion)   

        if opcion < 0 or opcion > 6:
            print("El número ingresado es incorrecto")
            continue

            #else:
                #print("el numero ingresado es incorrecto")

        match opcion:
            case 1:
                print("Resrva de Turno:")
                dia = input("Elegir día (1=Lunes, 2=Martes)")
                if not dia.isdigit():
                    print("Debe ingresar un numero")
                    continue

                dia = int(dia)    
                    
                if dia < 0 or dia > 3:
                    print("Debe ingresar un numero correcto")
                    continue

                if dia == 1:
                    if contador_lunes >= 4:
                        print("Error: El Lunes ya tiene los 4 turnos ocupados.")
                        continue

                    nombre = input("Ingrese su nombre: ").strip()

                    if nombre == lunes1 or nombre == lunes2 or nombre == lunes3 or nombre == lunes4:
                        print(f"Error: {nombre} ya tiene turno reservado el Lunes.")
                    else:
                        contador_lunes += 1
                        if lunes1 == "":
                            lunes1 = nombre
                        elif lunes2 == "":
                            lunes2 = nombre
                        elif lunes3 == "":
                            lunes3 = nombre
                        elif lunes4 == "":
                            lunes4 = nombre
                        print(f"Reserva confirmada para {nombre} el Lunes.")

                elif dia == 2:
                    if contador_martes >= 3:
                        print("Error: El Martes ya tiene los 3 turnos ocupados.")
                        continue

                    nombre = input("Ingrese su nombre: ").strip()

                # Verificacion de repetición
                    if nombre == martes1 or nombre == martes2 or nombre == martes3:
                        print(f"Error: {nombre} ya tiene turno reservado el Martes.")
                    else:
                        contador_martes += 1
                        if martes1 == "":
                            martes1 = nombre
                        elif martes2 == "":
                            martes2 = nombre
                        elif martes3 == "":
                            martes3 = nombre
                        print(f"Reserva confirmada para {nombre} el Martes.")

                else:
                    print("Debe ingresar un número correcto (1 o 2).")


                    

            case 2:
                print("Cancelar turno:")
                dia = input("Elegir día (1=Lunes, 2=Martes): ")

                if not dia.isdigit():
                    print("Debe ingresar un número")
                    continue

                dia = int(dia)
                nombre = input("Ingrese nombre del paciente: ").strip()

            # Validar solo letras
                if not nombre.isalpha():
                    print("Error: El nombre debe contener solo letras.")
                    continue

                if dia == 1:
                    if nombre == lunes1:
                        lunes1 = ""
                        print("Turno cancelado.")
                    elif nombre == lunes2:
                        lunes2 = ""
                        print("Turno cancelado.")
                    elif nombre == lunes3:
                        lunes3 = ""
                        print("Turno cancelado.")
                    elif nombre == lunes4:
                        lunes4 = ""
                        print("Turno cancelado.")
                    else:
                        print("No existe ese turno en Lunes.")

                elif dia == 2:
                    if nombre == martes1:
                        martes1 = ""
                        print("Turno cancelado.")
                    elif nombre == martes2:
                        martes2 = ""
                        print("Turno cancelado.")
                    elif nombre == martes3:
                        martes3 = ""
                        print("Turno cancelado.")
                    else:
                        print("No existe ese turno en Martes.")

                else:
                    print("Debe ingresar un número correcto (1 o 2).")

            case 3:
                print("Agenda del Dia: ")
                dia = input("Elegir día (1=Lunes, 2=Martes): ")

                if not dia.isdigit():
                    print("Debe ingresar un número")
                    continue

                dia = int(dia)

                if dia == 1:
                    print("\nAgenda Lunes:")
                    if lunes1 != "":
                        print("Turno 1:", lunes1)  
                    else: 
                        print("Turno 1: Libre")

                    if lunes2 != "":
                        print("Turno 2:", lunes2)  
                    else: 
                        print("Turno 2: Libre")

                    if lunes3 != "":
                        print("Turno 3:", lunes3)  
                    else: 
                        print("Turno 3: Libre")

                    if lunes4 != "":
                        print("Turno 4:", lunes4)  
                    else: 
                        print("Turno 4: Libre")            
                    

                elif dia == 2:
                    print("\nAgenda Martes:")
                    if martes1 != "":
                        print("Turno 1:", martes1)  
                    else: 
                        print("Turno 1: Libre")

                    if martes2 != "":
                        print("Turno 2:", martes2)  
                    else: 
                        print("Turno 2: Libre")  

                    if martes3 != "":
                        print("Turno 3:", martes3)  
                    else: 
                        print("Turno 3: Libre")      

                else:
                    print("Debe ingresar un número correcto (1 o 2).")

            case 4:
                ocupados_lunes = 0
                if lunes1 != "": 
                    ocupados_lunes += 1
                if lunes2 != "": 
                    ocupados_lunes += 1
                if lunes3 != "": 
                    ocupados_lunes += 1
                if lunes4 != "": 
                    ocupados_lunes += 1

                ocupados_martes = 0
                if martes1 != "": 
                    ocupados_martes += 1
                if martes2 != "": 
                    ocupados_martes += 1
                if martes3 != "": 
                    ocupados_martes += 1

                # Disponibles
                disponibles_lunes = 4 - ocupados_lunes
                disponibles_martes = 3 - ocupados_martes

                print("\nResumen general:")
                print(f"Lunes: {ocupados_lunes} ocupados, {disponibles_lunes} disponibles")
                print(f"Martes: {ocupados_martes} ocupados, {disponibles_martes} disponibles")

                # Día con más turnos
                if ocupados_lunes > ocupados_martes:
                    print("El día con más turnos es Lunes.")
                elif ocupados_martes > ocupados_lunes:
                    print("El día con más turnos es Martes.")
                elif ocupados_lunes == 0 and ocupados_martes == 0:
                    print("No hay turnos realizados en ningun dia")
                    
                else:
                    print("Empate: ambos días tienen la misma cantidad de turnos.")    

            case 5:
                print("Saliendo del programa... Saludos!")
                break