def ver_mascotas():
    try:
        with open("mascotas.txt", "r") as mascotas:
            m = mascotas.readlines()
            if m:
                for i in m:
                    print(i)
            else:
                print("No hay mascotas disponibles.")
    except FileNotFoundError:
        print("No existe el archivo")