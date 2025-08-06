import os
import shutil

def copiar_archivo(origen, destino):
    try:
        shutil.copy2(origen, destino)
        print(f"✅ Archivo copiado de {origen} a {destino}")
    except Exception as e:
        print(f"❌ Error al copiar: {e}")

def eliminar_archivo(ruta):
    try:
        os.remove(ruta)
        print(f"✅ Archivo eliminado: {ruta}")
    except Exception as e:
        print(f"❌ Error al eliminar: {e}")

def mover_archivo(origen, destino):
    try:
        shutil.move(origen, destino)
        print(f"✅ Archivo movido de {origen} a {destino}")
    except Exception as e:
        print(f"❌ Error al mover: {e}")

def menu():
    while True:
        print("\n--- MENÚ DE ARCHIVOS ---")
        print("1. Copiar y pegar archivo")
        print("2. Eliminar archivo")
        print("3. Mover archivo")
        print("4. Salir")

        opcion = input("Elige una opción (1-4): ")

        if opcion == '1':
            origen = input("Ruta del archivo a copiar: ")
            destino = input("Ruta destino (incluye el nombre del archivo): ")
            copiar_archivo(origen, destino)
        elif opcion == '2':
            ruta = input("Ruta del archivo a eliminar: ")
            eliminar_archivo(ruta)
        elif opcion == '3':
            origen = input("Ruta del archivo a mover: ")
            destino = input("Ruta destino (incluye el nombre del archivo): ")
            mover_archivo(origen, destino)
        elif opcion == '4':
            print("👋 Saliendo del programa.")
            break
        else:
            print("❌ Opción inválida, intenta de nuevo.")

if __name__ == "__main__":
    menu()
