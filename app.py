import streamlit as st
import sqlite3

ADMIN_USER = "husarph1"
ADMIN_PASS = "SpaceGh0st"

def init_db():
    conn = sqlite3.connect('trabajadores.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS trabajadores (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    puesto TEXT NOT NULL
                )''')
    conn.commit()
    conn.close()

def add_trabajador(nombre, puesto):
    conn = sqlite3.connect('trabajadores.db')
    c = conn.cursor()
    c.execute("INSERT INTO trabajadores (nombre, puesto) VALUES (?,?)",(nombre, puesto))
    conn.commit()
    conn.close()

def get_trabajadores():
    conn = sqlite3.connect('trabajadores.db')
    c = conn.cursor()
    c.execute("SELECT * FROM trabajadores")
    rows = c.fetchall()
    conn.close()
    return rows

st.title("Base de Datos de Trabajadores")

init_db()

# Login section
st.subheader("Acceso Administrador")
username = st.text_input("Usuario")
password = st.text_input("Contraseña", type="password")

is_admin = (username == ADMIN_USER and password == ADMIN_PASS)

if is_admin:
    st.success("Acceso concedido como administrador.")
    st.subheader("Añadir nuevo trabajador")
    nombre = st.text_input("Nombre del trabajador")
    puesto = st.text_input("Puesto del trabajador")

    if st.button("Añadir"):
        if nombre and puesto:
            add_trabajador(nombre, puesto)
            st.success("Trabajador añadido correctamente.")
        else:
            st.error("Rellena todos los campos.")

st.subheader("Lista de trabajadores")
rows = get_trabajadores()

for r in rows:
    st.write(f"**{r[1]}** — {r[2]}")
