from supabase import create_client, Client
from modelos import BAHI_Profesor

SUPABASE_URL = "https://alxhhmmjbgjbatqgqeqv.supabase.co"
SUPABASE_KEY = "sb_publishable_3dchXwnYqtmqdZP2QfjRBg_vF_xwh0b"

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

profesor_db: list[BAHI_Profesor] = []

def _fila_a_profesor(fila: dict) -> BAHI_Profesor:
    return BAHI_Profesor(
        id=fila["id"],
        dni=fila["dni"],
        nombre=fila["nombre"],
        apellido=fila["apellido"],
        telefono=fila["telefono"],
        correo=fila["correo"],
        grado_academico=fila["grado_academico"],
        especialidad=fila["especialidad"],
        curso=fila["curso"],
        activo=fila["activo"],
    )


def registrar_profesor(nuevo_profesor: BAHI_Profesor) -> BAHI_Profesor:
    existe = supabase.table("profesores").select("id").eq("dni", nuevo_profesor.dni).execute()
    if existe.data:
        raise ValueError(f"Ya existe un profesor registrado con el DNI {nuevo_profesor.dni}")

    # 2. Preparamos los datos (sin 'id' porque Supabase lo genera solo con serial)
    datos = {
        "dni": nuevo_profesor.dni,
        "nombre": nuevo_profesor.nombre,
        "apellido": nuevo_profesor.apellido,
        "telefono": nuevo_profesor.telefono,
        "correo": nuevo_profesor.correo,
        "grado_academico": nuevo_profesor.grado_academico,
        "especialidad": nuevo_profesor.especialidad,
        "curso": nuevo_profesor.curso,
        "activo": True,
    }

    # 3. Insertamos en la tabla 'profesores'
    respuesta = supabase.table("profesores").insert(datos).execute()
    return _fila_a_profesor(respuesta.data[0])

def listar_profesores() -> list[BAHI_Profesor]:
        respuesta = supabase.table("profesores").select("*").eq("activo", True).execute()
        return [_fila_a_profesor(fila) for fila in respuesta.data]

def buscar_profesor_por_dni(dni: str) -> BAHI_Profesor | None:
    respuesta = (
        supabase.table("profesores")
        .select("*")
        .eq("dni", dni)
        .eq("activo", True)
        .execute()
    )
    if respuesta.data:
        return _fila_a_profesor(respuesta.data[0])
    return None

def desactivar_profesor(dni: str) -> bool:
    profesor = buscar_profesor_por_dni(dni)
    if profesor:
        supabase.table("profesores").update({"activo": False}).eq("dni", dni).execute()
        return True
    return False
def actualizar_profesor(
    dni: str,
    telefono: str | None = None,
    correo: str | None = None,
    grado_academico: str | None = None,
    especialidad: str | None = None,
    curso: str | None = None,
) -> BAHI_Profesor:
    profesor = buscar_profesor_por_dni(dni)
    if not profesor:
        raise ValueError(f"No se encontró ningún profesor activo con el ID {dni}")

    # Solo actualizamos los campos que sí recibieron un valor nuevo
    cambios = {}
    if telefono:
            profesor.telefono = telefono
    if correo:
            profesor.correo = correo
    if grado_academico:
            profesor.grado_academico = grado_academico
    if especialidad:
            profesor.especialidad = especialidad
    if curso:
            profesor.curso = curso
    
    return profesor

def eliminar_profesor(dni:str) -> bool:
    profesor = buscar_profesor_por_dni(dni)
    if profesor:
        supabase.table("profesores").delete().eq("dni", dni).execute()
        return True
    return False