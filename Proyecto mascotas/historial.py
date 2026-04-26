def ver_historial():
    try:
        with open("historial.txt", "r") as historial:
            h = historial.readlines()
            if h:
                for i in h:
                    print(i)
            else:
                print("No se han adoptado mascotas.")
    except FileNotFoundError:
        print("No existe el archivo")