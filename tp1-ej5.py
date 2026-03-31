vida_jugador = 100
vida_enemigo = 100
pociones = 3
daño_base_jugador = 15
daño_enemigo = 12
turno_gladiador = True

nombre = input("Tu nombre... Gladiaor!: ").strip()
if nombre.isalpha():
    print("--- BIENVENIDO A LA ARENA --- ")
    print(f"Preparate para en combate! {nombre}")

while vida_jugador > 0 and vida_enemigo > 0:
    print(f"\n{nombre} (HP: {vida_jugador})")
    print(f"Enemigo (HP: {vida_enemigo}) // Pociones: {pociones}")
    print("Ahora voy a...:")
    print("1. Ataque Pesado")
    print("2. Ráfaga Veloz")
    print("3. Curar")

    opcion = input("Elija una opción (1-3): ")
    if not opcion.isdigit():
        print(f"{nombre} que haces! ataca o defiendete con un numero!!!")
        continue

    opcion = int(opcion)   

    if opcion < 0 or opcion > 4:
        print(f"Que haces gladiador! Con un numero {nombre}!!!")
        continue


    match opcion:
        case 1:  
            print("Ataque Pesadoooo!!!")
            if vida_enemigo < 20:
                daño_final = daño_base_jugador * 1.5
                print(f"¡Golpe Crítico! Atacaste al enemigo por {daño_final:.2f} puntos de daño.")
            else:
                daño_final = daño_base_jugador
                print(f"¡Atacaste al enemigo por {daño_final} puntos de daño!")
            vida_enemigo -= int(daño_final)

        case 2:
            print("Toma esto! Rafaga Veloz!!!")
            for i in range(3):
                vida_enemigo -= 5
                print("> Golpe conectado por 5 de daño... Bien!")

        case 3:
            print("Debo Curarme...")
            if pociones > 0:
                vida_jugador += 30
                pociones -= 1
                print(f"¡Usaste una poción! Recuperaste 30 HP. Pociones restantes: {pociones}")
            else:
                print("¡No quedan pociones! Pierdes el turno Gladiador...")

    
    if vida_enemigo > 0:
        vida_jugador -= daño_enemigo
        print(f">> ¡El enemigo contraataca por {daño_enemigo} puntos!")

    
    
    print(f"{nombre} (HP: {vida_jugador})")
    print(f"Enemigo (HP: {vida_enemigo})")
    print(f"Pociones restantes: {pociones}")
    print("---------------------")


if vida_jugador > 0 and vida_enemigo <= 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
    print("Siiiii!!! Gane!!!!")
elif vida_jugador <= 0:
    print("DERROTA. Has caído en combate.")
    print("Debo recuperarme... Y tendre mi revancha!!!!")