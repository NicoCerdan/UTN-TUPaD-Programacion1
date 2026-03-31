import random

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
contador_cerradura = 0

nombre = input("Agente, diganos su nombre por favor: ").strip()
if nombre.isalpha():
    print(f"Bienvenido Agente {nombre}")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and alarma == False:
    
        print("Que debemos hacer con la bomba?")
        print("1. Forzar cerradura")
        print("2. Hackear Panel")
        print("3. Descansar")
        
        opcion = input("Elija una opción (1-3): ")
        if not opcion.isdigit():
            print(f"Agente {nombre} debe ingresar un numero!")
            continue

        opcion = int(opcion)   

        if opcion < 0 or opcion > 4:
            print(f"El número ingresado es incorrecto agente {nombre}")
            continue

        match opcion:
            case 1: 
                energia = energia - 20
                tiempo = tiempo - 2
                contador_cerradura += 1
                if energia < 40:
                    print("Agente hay riesgo de alarma!")

                    opcion2 = input("Elija una opción (1-3): ")
                    if not opcion2.isdigit():
                        print(f"Agente {nombre} debe ingresar un numero!")
                        continue

                    opcion2 = int(opcion2)   

                    if opcion2 < 0 or opcion2 > 4:
                        print(f"El número ingresado es incorrecto agente {nombre}")
                        continue

                    if opcion2 == 3:
                        print(f"No agente {nombre} el dispositivo va a estallar!!!")
                        alarma = True

                if contador_cerradura == 3:
                    print("¡La cerradura se trabó! Se activo la alarma... Correeee!!!")
                    alarma = True
                    contador_cerradura = 0
                elif not alarma:
                    cerraduras_abiertas += 1

                print(f"Energía: {energia}")
                print(f"Tiempo restante: {tiempo}")
                print(f"Cerraduras abiertas: {cerraduras_abiertas}")
                print(f"Alarma: {alarma}")    

            case 2:
                energia = energia - 10
                tiempo = tiempo - 3
                contador_cerradura = 0
                letras = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"
                for i in range(1,5):
                    letra = random.choice(letras)
                    codigo_parcial += letra
                    print(f"Paso {i}: Codigo = {codigo_parcial}")
                    
                    if len(codigo_parcial) >=8 and cerraduras_abiertas < 3:
                        cerraduras_abiertas +=1
                        print("¡Se abrió una cerradura agente!")
                        print(f"Código final usado: {codigo_parcial}")
                        print(f"Cerraduras restantes: {cerraduras_abiertas}")

            case 3:
                energia = energia + 15
                tiempo = tiempo - 1
                contador_cerradura = 0
                if energia >= 100:
                    energia = 100

                if alarma == True:
                    energia = energia - 10
                    print ("La alarma se activo!")
                else:
                    print("La alarma no se activo... Bien!") 

                if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
                    print("¡El sistema se bloqueó por alarma!") 
                    break              

if cerraduras_abiertas == 3:
    print(f"\n¡VICTORIA! Abriste la bóveda Agente {nombre}!")
elif energia <= 0 or tiempo <= 0:
    print("\nDERROTA. Te quedaste sin recursos... Corre! Va a estallar!")
elif alarma:
    print(f"\nDERROTA. La alarma bloqueó el sistema agente {nombre}... Correeee!!!")