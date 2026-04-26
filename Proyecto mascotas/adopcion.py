contenido=[]
def adoptar_mascota(mascota):
    mascota=mascota.strip()
    try:
        with open("mascotas.txt") as mascotas:
            m = mascotas.readlines()
            for i in m:
                contenido.append(i.strip())
    except FileNotFoundError:
        print("Error")

   
    if mascota in contenido:
        for i in contenido:
            if i == mascota:
                contenido.remove(i)
        try:
            with open("mascotas.txt", "w", encoding='utf-8') as nuevoContenido:
                for i in contenido:
                    nuevoContenido.writelines(i + "\n")
        except FileNotFoundError:
            print("Archivo no encontrado.")

        try:
            with open("historial.txt", "a", encoding='utf-8') as historial:
                historial.write(mascota + "\n")
                print("Mascota adoptada!!")
        except FileNotFoundError:
            print("Archivo no encontrado.")
    else:
        print("No existe la mascota.")

    