from modelos import BAHI_Profesor
from servicios import (
    registrar_profesor,
    listar_profesores,
    buscar_profesor_por_dni,
    actualizar_profesor,
    desactivar_profesor,
    eliminar_profesor,
)

def mostrar_menu():
    print("\n==== SISTEMA DE REGISTRO DE PROFESORES ===")
    print("1. Registrar Profesor")
    print("2. Ver Registro")
    print("3. Buscar profesores por dni")
    print("4. Editar datos de profesor")
    print("5. Desactivar profesor")
    print("6. Eliminar profesor")
    print("7. SALIR")

def ejecutar():
    while True:
        mostrar_menu()
        opcion = input("Elige una opción (1-7): ")

        try:
            if opcion == "1":
                print("\n===Nuevo Registro ==")
                dni = input("DNI: ")
                nombre = input("Nombre: ")
                apellido = input("Apellido: ")
                telefono = input("Teléfono: ")
                correo = input("Correo: ")
                grado = input("Grado académico (Lic.|Mg.|Dr.): ")
                especialidad = input("Especialidad: ")
                curso = input("Curso: ")

                nuevo =  BAHI_Profesor(
                    id=None,
                    dni=dni,
                    nombre=nombre,
                    apellido=apellido,
                    telefono=telefono,
                    correo=correo,
                    grado_academico=grado,
                    especialidad=especialidad,
                    curso=curso,
                    activo=True,
                )

                guardado = registrar_profesor(nuevo)
                print(f"Profesor Registrado correctamente (ID: {guardado.id}).")
            elif opcion == "2":
                print("\n== Lista de Profesores Activos ==")
                lista = listar_profesores()
                if not lista:
                    print("No hay profesores registrados aún.")
                for p in lista:
                    print(f"[{p.id}] {p.nombre} {p.apellido} | DNI: {p.dni} | Curso: {p.curso}")

            elif opcion == "3":
                dni = input("\nIngresa el DNI a buscar: ")
                prof = buscar_profesor_por_dni(dni)
                if prof:
                    print(f"Encontrado: {prof.grado_academico} {prof.nombre} {prof.apellido} - {prof.especialidad} ({prof.correo})")
                else:
                    print(" No se encontró un profesor activo con ese DNI.")

            elif opcion == "4":
                print("\n== Editar Profesor ==")
                dni = input("DNI del profesor a editar: ")
                telefono = input("Nuevo teléfono: ") or None
                correo = input("Nuevo correo: ") or None
                grado = input("Nuevo grado académico: ") or None
                especialidad = input("Nueva especialidad: ") or None
                curso = input("Nuevo curso: ") or None

                actualizado = actualizar_profesor(
                    id=None,
                    dni=dni,
                    telefono=telefono,
                    correo=correo,
                    grado_academico=grado,
                    especialidad=especialidad,
                    curso=curso,
                )
                print(f"Datos actualizados de {actualizado.nombre} {actualizado.apellido}.")

            elif opcion == "5":
                dni = input("\nDNI del profesor: ")
                if desactivar_profesor(dni):
                    print("Profesor desactivado correctamente.")
                else:
                    print("No se encontró un profesor activo con ese DNI.")

            elif opcion == "6":
                dni = input("\nDNI del profesor a eliminar: ")
                if eliminar_profesor(dni):
                    print(" Profesor eliminado de la memoria.")
                else:
                    print("No se encontró un profesor activo con ese DNI.")

            elif opcion == "7":
                print("Saliendo del sistema...")
                break

            else:
                print("Opción incorrecta. solo del 1 al 7.")

        except ValueError as error:
            # Aquí atrapamos los 'raise ValueError' que lanzamos en servicios.py
            print(f"Error: {error}")


if __name__ == "__main__":
    ejecutar()