import streamlit as st
import pandas as pd

st.set_page_config(page_title="Torneo Forjadores", page_icon="⚽", layout="wide")

# --- 1. SEGURIDAD Y LIMPIEZA MAESTRA ---
st.sidebar.markdown("### 🛠️ Control de Mesa (Admin)")
with st.sidebar.expander("🧹 Reiniciar Campeonato"):
    password = st.text_input("Clave de Administrador:", type="password")
    if st.button("CONFIRMAR LIMPIEZA TOTAL"):
        if password == "230297":
            claves_a_borrar = ['r1_partidos', 'r2_partidos', 'r3_partidos', 'r4_partidos', 'r5_partidos', 
                               'sorteos_manuales', 'tablas_r1_generadas', 'tablas_r2_generadas']
            for key in claves_a_borrar:
                if key in st.session_state: del st.session_state[key]
            st.success("¡Datos borrados exitosamente!")
            st.rerun()
        else:
            st.error("❌ Clave incorrecta.")

# --- 2. PERSISTENCIA EN MEMORIA ---
if 'equipos_a' not in st.session_state: st.session_state.equipos_a = ["1RA SEC", "2DA. SEC", "3RA SEC", "6TA SEC", "7MA SEC", "9NA SEC"]
if 'equipos_b' not in st.session_state: st.session_state.equipos_b = ["4TA  SEC", "5TA SEC", "8VA SEC", "10MA SEC", "11AVA SEC", "12AVA SEC"]

if 'tablas_r1_generadas' not in st.session_state: st.session_state.tablas_r1_generadas = False
if 'tablas_r2_generadas' not in st.session_state: st.session_state.tablas_r2_generadas = False

columnas = ['PJ', 'PG', 'PE', 'PP', 'GF', 'GC', 'DG', 'TA', 'TR', 'PG1', 'DISC', 'PTS']

# Carga forzada del fixture de la Primera Rueda
fixture_oficial = [
    {"cancha": "Cancha 1", "id": "R1_P1", "eq1": "7MA SEC", "eq2": "3RA SEC", "g1": 0, "g2": 0, "ta1": 0, "tr1": 0, "ta2": 0, "tr2": 0, "primer_gol": "Ninguno", "fin": False},
    {"cancha": "Cancha 1", "id": "R1_P2", "eq1": "9NA SEC", "eq2": "1RA SEC", "g1": 0, "g2": 0, "ta1": 0, "tr1": 0, "ta2": 0, "tr2": 0, "primer_gol": "Ninguno", "fin": False},
    {"cancha": "Cancha 1", "id": "R1_P3", "eq1": "2DA. SEC", "eq2": "6TA SEC", "g1": 0, "g2": 0, "ta1": 0, "tr1": 0, "ta2": 0, "tr2": 0, "primer_gol": "Ninguno", "fin": False},
    {"cancha": "Cancha 2", "id": "R1_P4", "eq1": "5TA SEC", "eq2": "8VA SEC", "g1": 0, "g2": 0, "ta1": 0, "tr1": 0, "ta2": 0, "tr2": 0, "primer_gol": "Ninguno", "fin": False},
    {"cancha": "Cancha 2", "id": "R1_P5", "eq1": "10MA SEC", "eq2": "11AVA SEC", "g1": 0, "g2": 0, "ta1": 0, "tr1": 0, "ta2": 0, "tr2": 0, "primer_gol": "Ninguno", "fin": False},
    {"cancha": "Cancha 2", "id": "R1_P6", "eq1": "4TA  SEC", "eq2": "12AVA SEC", "g1": 0, "g2": 0, "ta1": 0, "tr1": 0, "ta2": 0, "tr2": 0, "primer_gol": "Ninguno", "fin": False},
]
if 'r1_partidos' not in st.session_state or len(st.session_state.r1_partidos) < 6:
    st.session_state.r1_partidos = fixture_oficial

if 'r2_partidos' not in st.session_state:
    st.session_state.r2_partidos = {
        "A_P1": {"g1": 0, "g2": 0, "ta1": 0, "tr1": 0, "ta2": 0, "tr2": 0, "primer_gol": "Ninguno", "fin": False, "serie": "A"},
        "A_P2": {"g1": 0, "g2": 0, "ta1": 0, "tr1": 0, "ta2": 0, "tr2": 0, "primer_gol": "Ninguno", "fin": False, "serie": "A"},
        "B_P1": {"g1": 0, "g2": 0, "ta1": 0, "tr1": 0, "ta2": 0, "tr2": 0, "primer_gol": "Ninguno", "fin": False, "serie": "B"},
        "B_P2": {"g1": 0, "g2": 0, "ta1": 0, "tr1": 0, "ta2": 0, "tr2": 0, "primer_gol": "Ninguno", "fin": False, "serie": "B"},
    }

if 'r3_partidos' not in st.session_state: st.session_state.r3_partidos = {"Q1": {"g1": 0, "g2": 0, "fin": False}, "Q2": {"g1": 0, "g2": 0, "fin": False}, "Q3": {"g1": 0, "g2": 0, "fin": False}, "Q4": {"g1": 0, "g2": 0, "fin": False}}
if 'r4_partidos' not in st.session_state: st.session_state.r4_partidos = {"SF1": {"g1": 0, "g2": 0, "fin": False}, "SF2": {"g1": 0, "g2": 0, "fin": False}}
if 'r5_partidos' not in st.session_state: st.session_state.r5_partidos = {"3P": {"g1": 0, "g2": 0, "fin": False}, "1P": {"g1": 0, "g2": 0, "fin": False}}
if 'sorteos_manuales' not in st.session_state: st.session_state.sorteos_manuales = {}

# --- 3. MOTOR DE PROCESAMIENTO Y TRANSPARENCIA ---
def procesar_fase(partidos, equipos_lista):
    df = pd.DataFrame(0, index=equipos_lista, columns=columnas)
    for p in partidos:
        if p["fin"] and p["eq1"] in df.index and p["eq2"] in df.index:
            eq1, eq2, g1, g2 = p["eq1"], p["eq2"], p["g1"], p["g2"]
            df.loc[eq
