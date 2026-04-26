def agregar_mascota(mascota):
    try:
        with open("mascotas.txt", "r", encoding='utf-8') as mascotas:
            m = mascotas.readlines()
            for i in m:
                x=i.strip()
                if mascota==x:
                    print("La mascota ya está registrada.")
                    return

    except FileNotFoundError:
        print("Error")
    try:
        with open("mascotas.txt", "a", encoding='utf-8') as mascotas:
            mascotas.write(mascota + "\n")

    except FileNotFoundError:
        print("Error.")