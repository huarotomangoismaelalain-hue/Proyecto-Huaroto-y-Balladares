import streamlit as st
import pandas as pd

from modelos import BAHI_Profesor
from servicios import (
    registrar_profesor,
    listar_profesores,
    buscar_profesor_por_dni,
    actualizar_profesor,
    desactivar_profesor,
    eliminar_profesor,
)

st.set_page_config(
    page_title="Sistema de Registro de Profesores",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
.streamlit/
    config.toml
    
    [theme]
    base = "dark"
    primaryColor = "#E34B63"
    backgroundColor = "#171614"
    secondaryBackgroundColor = "#211F1D"
    textColor = "#F5F1EC"
    font = "sans serif"
.stApp {
    background-color: #171614;
    color: #F5F1EC;
}

[data-testid="stSidebar"] {
    background-color: #211F1D;
    border-right: 1px solid #38332F;
}

[data-testid="stSidebar"] .stRadio label {
    color: #F5F1EC;
}

h1, h2, h3 {
    color: #F5F1EC !important;
}

p, label {
    color: #E5DED7;
}

div[data-baseweb="input"] input,
div[data-baseweb="select"] > div,
div[data-baseweb="textarea"] textarea {
    background-color: #302C29;
    color: white;
    border-color: #514A44;
}

.stButton > button {
    background-color: #E34B63;
    color: white;
    border: none;
    border-radius: 7px;
    padding: 8px 20px;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #C93650;
    color: white;
}

div[data-testid="stForm"] {
    background-color: #211F1D;
    padding: 22px;
    border: 1px solid #49433E;
    border-radius: 10px;
}

div[data-testid="stMetric"] {
    background-color: #292623;
    border: 1px solid #403A35;
    padding: 18px;
    border-radius: 10px;
}

[data-testid="stDataFrame"] {
    border: 1px solid #403A35;
    border-radius: 8px;
}

hr {
    border-color: #403A35;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# FUNCIONES AUXILIARES
# ==========================================

def obtener_registros():
    return listar_profesores()


def mostrar_tabla(lista):
    if lista:
        datos = [
            {
                "ID": p.id,
                "DNI": p.dni,
                "Nombre": p.nombre,
                "Apellido": p.apellido,
                "Teléfono": p.telefono,
                "Correo": p.correo,
                "Grado académico": p.grado_academico,
                "Especialidad": p.especialidad,
                "Curso": p.curso,
            }
            for p in lista
        ]

        st.dataframe(
            pd.DataFrame(datos),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No hay profesores registrados.")

with st.sidebar:

    st.markdown("# 🎓 Sistema de Profesores")
    st.caption("Administración Academica")

    

    st.markdown("### Menú Principal")

    opcion = st.radio(
        "Selecciona una sección:",
        [
            "📊 Panel Principal",
            "👨‍🏫 Profesores",
            "➕ Registrar Profesor",
            "🔍 Buscar Profesor",
            "✏️ Editar Profesor",
            "⛔ Desactivar Profesor",
            "🗑️ Eliminar Profesor",
        ],
        label_visibility="collapsed"
    )

    st.markdown("---")

    st.caption("Sistema conectado a Supabase")

try:

    if opcion == "📊 Panel Principal":

        st.title("🎓 Gestión de Profesores")
        st.caption("Panel de administración del registro académico")

        lista = obtener_registros()

        total_profesores = len(lista)
        total_cursos = len(set(p.curso for p in lista if p.curso))

        st.markdown("---")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "👨‍🏫 Profesores activos",
                total_profesores
            )

        with col2:
            st.metric(
                "📚 Cursos registrados",
                total_cursos
            )

        st.markdown("---")

        st.subheader("📋 Últimos registros")

        mostrar_tabla(lista[-5:][::-1])


    elif opcion == "👨‍🏫 Profesores":

        st.title("👨‍🏫 Gestión de Profesores")

        st.markdown("---")

        lista = obtener_registros()

        st.subheader("📋 Registro de profesores activos")

        if lista:
            st.caption(f"Total de profesores: {len(lista)}")

        mostrar_tabla(lista)


    # ======================================
    # REGISTRAR PROFESOR
    # ======================================

    elif opcion == "➕ Registrar Profesor":

        st.title(" Registrar Nuevo Profesor")

        st.caption("Completa los datos para registrar un nuevo docente.")

        st.markdown("---")

        with st.form("form_registrar"):

            col1, col2 = st.columns(2)

            with col1:
                dni = st.text_input("DNI")
                nombre = st.text_input("Nombre")
                apellido = st.text_input("Apellido")
                telefono = st.text_input("Teléfono")

            with col2:
                correo = st.text_input("Correo electrónico")
                grado = st.selectbox(
                    "Grado académico",
                    ["Lic.", "Mg.", "Dr."]
                )
                especialidad = st.text_input("Especialidad")
                curso = st.text_input("Curso")

            st.markdown("---")

            enviar = st.form_submit_button(
                " Registrar Profesor",
                use_container_width=True
            )

        if enviar:

            if not all([
                dni, nombre, apellido, telefono,
                correo, grado, especialidad, curso
            ]):
                st.warning("Completa todos los campos.")

            else:

                nuevo = BAHI_Profesor(
                    id=None,
                    dni=dni.strip(),
                    nombre=nombre.strip(),
                    apellido=apellido.strip(),
                    telefono=telefono.strip(),
                    correo=correo.strip(),
                    grado_academico=grado,
                    especialidad=especialidad.strip(),
                    curso=curso.strip(),
                    activo=True
                )

                guardado = registrar_profesor(nuevo)

                st.success(
                    f"Profesor registrado correctamente. ID: {guardado.id}"
                )

    elif opcion == "🔍 Buscar Profesor":

        st.title("🔍 Buscar Profesor")

        st.markdown("---")

        with st.form("form_buscar"):

            dni = st.text_input("Ingresa el DNI del profesor")

            buscar = st.form_submit_button(
                "🔍 Buscar Profesor"
            )

        if buscar:

            if not dni.strip():
                st.warning("Ingresa un DNI.")
            else:
                prof = buscar_profesor_por_dni(dni.strip())

                if prof:

                    st.success("Profesor encontrado")

                    col1, col2 = st.columns(2)

                    with col1:
                        st.write(f"**ID:** {prof.id}")
                        st.write(f"**DNI:** {prof.dni}")
                        st.write(f"**Nombre:** {prof.nombre}")
                        st.write(f"**Apellido:** {prof.apellido}")
                        st.write(f"**Teléfono:** {prof.telefono}")

                    with col2:
                        st.write(f"**Correo:** {prof.correo}")
                        st.write(f"**Grado:** {prof.grado_academico}")
                        st.write(f"**Especialidad:** {prof.especialidad}")
                        st.write(f"**Curso:** {prof.curso}")

                else:
                    st.warning("No se encontró un profesor activo con ese DNI.")


    elif opcion == "✏️ Editar Profesor":

        st.title("✏️ Modificar Datos del Profesor")

        st.markdown("---")

        with st.form("form_editar"):

            dni = st.text_input("DNI del profesor")

            st.caption(
                "Deja vacío cualquier campo que no quieras modificar."
            )

            col1, col2 = st.columns(2)

            with col1:
                telefono = st.text_input("Nuevo teléfono")
                correo = st.text_input("Nuevo correo")
                grado = st.selectbox(
                    "Nuevo grado académico",
                    ["Sin cambios", "Lic.", "Mg.", "Dr."]
                )

            with col2:
                especialidad = st.text_input("Nueva especialidad")
                curso = st.text_input("Nuevo curso")

            guardar = st.form_submit_button(
                "💾 Guardar Cambios",
                use_container_width=True
            )

        if guardar:

            if not dni.strip():
                st.warning("Ingresa el DNI del profesor.")

            else:

                actualizado = actualizar_profesor(
                    dni=dni.strip(),
                    telefono=telefono.strip() or None,
                    correo=correo.strip() or None,
                    grado_academico=(
                        None if grado == "Sin cambios" else grado
                    ),
                    especialidad=especialidad.strip() or None,
                    curso=curso.strip() or None
                )

                st.success(
                    f"Datos actualizados de {actualizado.nombre} "
                    f"{actualizado.apellido}."
                )

    elif opcion == "⛔ Desactivar Profesor":

        st.title("⛔ Desactivar Profesor")

        st.markdown("---")

        with st.form("form_desactivar"):

            dni = st.text_input("DNI del profesor")

            confirmar = st.checkbox(
                "Confirmo que deseo desactivar este profesor."
            )

            desactivar = st.form_submit_button(
                "Desactivar Profesor",
                use_container_width=True
            )

        if desactivar:

            if not dni.strip():
                st.warning("Ingresa el DNI.")

            elif not confirmar:
                st.warning("Debes confirmar la operación.")

            elif desactivar_profesor(dni.strip()):
                st.success("Profesor desactivado correctamente.")

            else:
                st.warning("No se encontró un profesor activo.")


    elif opcion == "🗑️ Eliminar Profesor":

        st.title("🗑️ Eliminar Profesor")

        st.markdown("---")

        st.warning(
            "Atención: esta operación elimina permanentemente "
            "el registro de la base de datos."
        )

        with st.form("form_eliminar"):

            dni = st.text_input("DNI del profesor a eliminar")

            confirmar = st.checkbox(
                "Confirmo que deseo eliminar este registro."
            )

            eliminar = st.form_submit_button(
                "🗑️ Eliminar Profesor",
                use_container_width=True
            )

        if eliminar:

            if not dni.strip():
                st.warning("Ingresa el DNI.")

            elif not confirmar:
                st.warning("Debes confirmar la eliminación.")

            elif eliminar_profesor(dni.strip()):
                st.success("Profesor eliminado correctamente.")

            else:
                st.warning("No se encontró un profesor activo.")


except ValueError as error:

    st.error(f"Error: {error}")

except Exception as error:

    st.error(f"Ocurrió un error al procesar la operación: {error}")
