from mascotas import ver_mascotas
from agregar import agregar_mascota
from adopcion import adoptar_mascota
from historial import ver_historial
def main():
    while True:
        print("¡Bienvenido al refugio de mascotas!")
        print("Selecciona la opción que deseas realizar:")
        print("1. Ver mascotas disponibles")
        print("2. Adoptar mascota")
        print("3. Ver historial de mascotas adoptadas")
        print("4. Agregar mascota")
        print("5. Salir")

        opcion = input()

        if opcion == '1':
            ver_mascotas()
        elif opcion == '3':
            ver_historial()
        elif opcion == '2':
            print("Escribe la mascota que desees adoptar:")
            mascota=input()
            adoptar_mascota(mascota)
        elif opcion == '4':
            print("Escribe la mascota que desees agregar:")
            mascota=input()
            agregar_mascota(mascota)
        elif opcion == '5':
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    main()