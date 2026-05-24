import streamlit as st
import pandas as pd

st.set_page_config(page_title="Torneo Forjadores", page_icon="⚽", layout="wide")

# --- 1. SEGURIDAD Y ROLES DE USUARIO ---
if 'es_admin' not in st.session_state: 
    st.session_state.es_admin = False

st.sidebar.markdown("### 🔐 Acceso al Sistema")
if not st.session_state.es_admin:
    st.sidebar.info("👀 **MODO VISOR:** Estás viendo los resultados en vivo. Solo lectura.")
    pwd = st.sidebar.text_input("Clave de Administrador:", type="password")
    if st.sidebar.button("Desbloquear Mesa de Control"):
        if pwd == "230297":
            st.session_state.es_admin = True
            st.rerun()
        else:
            st.sidebar.error("❌ Clave incorrecta.")
else:
    st.sidebar.success("👑 **MODO ADMINISTRADOR ACTIVADO**")
    if st.sidebar.button("Cerrar Sesión (Volver a Visor)"):
        st.session_state.es_admin = False
        st.rerun()
    
    st.sidebar.markdown("---")
    with st.sidebar.expander("🧹 Reiniciar Campeonato (Zona de Peligro)"):
        if st.button("CONFIRMAR LIMPIEZA TOTAL"):
            claves_a_borrar = ['r1_partidos', 'r2_partidos', 'r3_partidos', 'r4_partidos', 'r5_partidos', 
                               'sorteos_manuales', 'tablas_r1_generadas', 'tablas_r2_generadas']
            for key in claves_a_borrar:
                if key in st.session_state: del st.session_state[key]
            st.success("¡Datos borrados exitosamente!")
            st.rerun()

# --- 2. PERSISTENCIA EN MEMORIA ---
if 'equipos_a' not in st.session_state: st.session_state.equipos_a = ["1RA SEC", "2DA. SEC", "3RA SEC", "6TA SEC", "7MA SEC", "9NA SEC"]
if 'equipos_b' not in st.session_state: st.session_state.equipos_b = ["4TA  SEC", "5TA SEC", "8VA SEC", "10MA SEC", "11AVA SEC", "12AVA SEC"]

if 'tablas_r1_generadas' not in st.session_state: st.session_state.tablas_r1_generadas = False
if 'tablas_r2_generadas' not in st.session_state: st.session_state.tablas_r2_generadas = False

columnas = ['PJ', 'PG', 'PE', 'PP', 'GF', 'GC', 'DG', 'TA', 'TR', 'PG1', 'DISC', 'PTS']

# Carga forzada del fixture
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

# --- 3. MOTOR DE PROCESAMIENTO ---
def procesar_fase(partidos, equipos_lista):
    df = pd.DataFrame(0, index=equipos_lista, columns=columnas)
    for p in partidos:
        if p["fin"] and p["eq1"] in df.index and p["eq2"] in df.index:
            eq1, eq2, g1, g2 = p["eq1"], p["eq2"], p["g1"], p["g2"]
            df.loc[eq1, 'PJ'] += 1; df.loc[eq2, 'PJ'] += 1
            df.loc[eq1, 'GF'] += g1; df.loc[eq1, 'GC'] += g2
            df.loc[eq2, 'GF'] += g2; df.loc[eq2, 'GC'] += g1
            df.loc[eq1, 'TA'] += p.get("ta1", 0); df.loc[eq1, 'TR'] += p.get("tr1", 0)
            df.loc[eq2, 'TA'] += p.get("ta2", 0); df.loc[eq2, 'TR'] += p.get("tr2", 0)
            
            df.loc[eq1, 'DISC'] = (df.loc[eq1, 'TA'] * 1) + (df.loc[eq1, 'TR'] * 3)
            df.loc[eq2, 'DISC'] = (df.loc[eq2, 'TA'] * 1) + (df.loc[eq2, 'TR'] * 3)
            
            if p.get("primer_gol") == eq1: df.loc[eq1, 'PG1'] += 1
            elif p.get("primer_gol") == eq2: df.loc[eq2, 'PG1'] += 1
                
            if g1 > g2: df.loc[eq1, 'PG'] += 1; df.loc[eq1, 'PTS'] += 3; df.loc[eq2, 'PP'] += 1
            elif g1 < g2: df.loc[eq2, 'PG'] += 1; df.loc[eq2, 'PTS'] += 3; df.loc[eq1, 'PP'] += 1
            else: df.loc[eq1, 'PE'] += 1; df.loc[eq2, 'PE'] += 1; df.loc[eq1, 'PTS'] += 1; df.loc[eq2, 'PTS'] += 1
    
    df['DG'] = df['GF'] - df['GC']
    df = df.sort_values(by=['PTS', 'DG', 'GF', 'PG1', 'DISC'], ascending=[False, False, False, False, True])
    df = df.rename(columns={'PG1': 'Aperturas (1er Gol)', 'DISC': 'Pts Castigo (Fair Play)'})
    columnas_finales = ['PJ', 'PG', 'PE', 'PP', 'GF', 'GC', 'DG', 'PTS', 'Aperturas (1er Gol)', 'TA', 'TR', 'Pts Castigo (Fair Play)']
    return df[columnas_finales]

def detectar_empate(df, i, j):
    if len(df) <= max(i, j): return False
    crit = ['PTS', 'DG', 'GF', 'Aperturas (1er Gol)', 'Pts Castigo (Fair Play)']
    return (df.iloc[i][crit] == df.iloc[j][crit]).all()

def actualizar_todo_el_torneo():
    if st.session_state.es_admin:
        for p in st.session_state.r1_partidos:
            pid = p["id"]
            p["g1"] = st.session_state.get(f"g1_{pid}", p["g1"]); p["g2"] = st.session_state.get(f"g2_{pid}", p["g2"])
            p["ta1"] = st.session_state.get(f"ta1_{pid}", p["ta1"]); p["tr1"] = st.session_state.get(f"tr1_{pid}", p["tr1"])
            p["ta2"] = st.session_state.get(f"ta2_{pid}", p["ta2"]); p["tr2"] = st.session_state.get(f"tr2_{pid}", p["tr2"])
            p["fin"] = st.session_state.get(f"fin_{pid}", p["fin"])
            p["primer_gol"] = st.session_state.get(f"pg_{pid}", p["primer_gol"])

        for r_dict in [st.session_state.r2_partidos, st.session_state.r3_partidos, st.session_state.r4_partidos, st.session_state.r5_partidos]:
            for k, v in r_dict.items():
                v["g1"] = st.session_state.get(f"g1_{k}", v["g1"]); v["g2"] = st.session_state.get(f"g2_{k}", v["g2"])
                v["fin"] = st.session_state.get(f"fin_{k}", v["fin"])
                if "ta1" in v:
                    v["ta1"] = st.session_state.get(f"ta1_{k}", v["ta1"]); v["tr1"] = st.session_state.get(f"tr1_{k}", v["tr1"])
                    v["ta2"] = st.session_state.get(f"ta2_{k}", v["ta2"]); v["tr2"] = st.session_state.get(f"tr2_{k}", v["tr2"])
                    v["primer_gol"] = st.session_state.get(f"pg_{k}", v["primer_gol"])

    tabla_r1_a = procesar_fase(st.session_state.r1_partidos, st.session_state.equipos_a)
    tabla_r1_b = procesar_fase(st.session_state.r1_partidos, st.session_state.equipos_b)
    
    top_a = list(tabla_r1_a.index); top_b = list(tabla_r1_b.index)
    
    empate_1a = detectar_empate(tabla_r1_a, 0, 1); empate_6a = detectar_empate(tabla_r1_a, 4, 5)
    empate_1b = detectar_empate(tabla_r1_b, 0, 1); empate_6b = detectar_empate(tabla_r1_b, 4, 5)

    if empate_1a and "S_R1_A_1P" in st.session_state.sorteos_manuales and top_a[1] == st.session_state.sorteos_manuales["S_R1_A_1P"]: top_a[0], top_a[1] = top_a[1], top_a[0]
    if empate_6a and "S_R1_A_ELIM" in st.session_state.sorteos_manuales and top_a[4] == st.session_state.sorteos_manuales["S_R1_A_ELIM"]: top_a[4], top_a[5] = top_a[5], top_a[4]
    if empate_1b and "S_R1_B_1P" in st.session_state.sorteos_manuales and top_b[1] == st.session_state.sorteos_manuales["S_R1_B_1P"]: top_b[0], top_b[1] = top_b[1], top_b[0]
    if empate_6b and "S_R1_B_ELIM" in st.session_state.sorteos_manuales and top_b[4] == st.session_state.sorteos_manuales["S_R1_B_ELIM"]: top_b[4], top_b[5] = top_b[5], top_b[4]

    directo_1a, directo_1b = top_a[0], top_b[0]
    tabla_r2_a, tabla_r2_b = pd.DataFrame(), pd.DataFrame()
    empate_r2_a, empate_r2_b = False, False
    
    if st.session_state.tablas_r1_generadas:
        s2_a_comp = [top_a[1], top_a[3], top_b[2], top_b[4]]
        s2_b_comp = [top_b[1], top_b[3], top_a[2], top_a[4]]
        
        st.session_state.r2_partidos["A_P1"].update({"eq1": s2_a_comp[0], "eq2": s2_a_comp[3], "desc": f"2°A ({s2_a_comp[0]}) VS 5°B ({s2_a_comp[3]})"})
        st.session_state.r2_partidos["A_P2"].update({"eq1": s2_a_comp[1], "eq2": s2_a_comp[2], "desc": f"4°A ({s2_a_comp[1]}) VS 3°B ({s2_a_comp[2]})"})
        st.session_state.r2_partidos["B_P1"].update({"eq1": s2_b_comp[0], "eq2": s2_b_comp[3], "desc": f"2°B ({s2_b_comp[0]}) VS 5°A ({s2_b_comp[3]})"})
        st.session_state.r2_partidos["B_P2"].update({"eq1": s2_b_comp[1], "eq2": s2_b_comp[2], "desc": f"4°B ({s2_b_comp[1]}) VS 3°A ({s2_b_comp[2]})"})

        tabla_r2_a = procesar_fase([p for p in st.session_state.r2_partidos.values() if p["serie"] == "A"], s2_a_comp)
        tabla_r2_b = procesar_fase([p for p in st.session_state.r2_partidos.values() if p["serie"] == "B"], s2_b_comp)

        empate_r2_a = detectar_empate(tabla_r2_a, 2, 3) 
        empate_r2_b = detectar_empate(tabla_r2_b, 2, 3)

        clas_a = list(tabla_r2_a.index); clas_b = list(tabla_r2_b.index)

        if empate_r2_a and "S_R2_A_ELIM" in st.session_state.sorteos_manuales and clas_a[2] == st.session_state.sorteos_manuales["S_R2_A_ELIM"]: clas_a[2], clas_a[3] = clas_a[3], clas_a[2]
        if empate_r2_b and "S_R2_B_ELIM" in st.session_state.sorteos_manuales and clas_b[2] == st.session_state.sorteos_manuales["S_R2_B_ELIM"]: clas_b[2], clas_b[3] = clas_b[3], clas_b[2]

        if st.session_state.tablas_r2_generadas:
            lista_cuartos_a = [directo_1a] + clas_a[:3]
            lista_cuartos_b = [directo_1b] + clas_b[:3]

            st.session_state.r3_partidos["Q1"].update({"cancha": "Cancha 1", "eq1": lista_cuartos_a[0], "eq2": lista_cuartos_b[3], "desc": f"1°A Directo ({lista_cuartos_a[0]}) VS 3° de R2-B ({lista_cuartos_b[3]})"})
            st.session_state.r3_partidos["Q2"].update({"cancha": "Cancha 1", "eq1": lista_cuartos_a[2], "eq2": lista_cuartos_b[1], "desc": f"2° de R2-A ({lista_cuartos_a[2]}) VS 1° de R2-B ({lista_cuartos_b[1]})"})
            
            st.session_state.r3_partidos["Q3"].update({"cancha": "Cancha 2", "eq1": lista_cuartos_b[0], "eq2": lista_cuartos_a[3], "desc": f"1°B Directo ({lista_cuartos_b[0]}) VS 3° de R2-A ({lista_cuartos_a[3]})"})
            st.session_state.r3_partidos["Q4"].update({"cancha": "Cancha 2", "eq1": lista_cuartos_a[1], "eq2": lista_cuartos_b[2], "desc": f"1° de R2-A ({lista_cuartos_a[1]}) VS 2° de R2-B ({lista_cuartos_b[2]})"})

            def el_ganador_directo(p_id, default):
                p = st.session_state.r3_partidos[p_id]
                if not p["fin"]: return default
                if p["g1"] == p["g2"]: return st.session_state.sorteos_manuales.get(p_id, default)
                return p["eq1"] if p["g1"] > p["g2"] else p["eq2"]

            g_q1, g_q2 = el_ganador_directo("Q1", "Ganador Q1"), el_ganador_directo("Q2", "Ganador Q2")
            g_q3, g_q4 = el_ganador_directo("Q3", "Ganador Q3"), el_ganador_directo("Q4", "Ganador Q4")

            st.session_state.r4_partidos["SF1"].update({"cancha": "Cancha 1", "eq1": g_q1, "eq2": g_q2, "desc": f"Semifinal 1: {g_q1} VS {g_q2}"})
            st.session_state.r4_partidos["SF2"].update({"cancha": "Cancha 2", "eq1": g_q4, "eq2": g_q3, "desc": f"Semifinal 2: {g_q4} VS {g_q3}"})

            sf1, sf2 = st.session_state.r4_partidos["SF1"], st.session_state.r4_partidos["SF2"]
            
            if sf1["fin"] and sf2["fin"]:
                gan_sf1 = sf1["eq1"] if sf1["g1"] > sf1["g2"] else (sf1["eq2"] if sf1["g1"] < sf1["g2"] else st.session_state.sorteos_manuales.get("SF1", sf1["eq1"]))
                per_sf1 = sf1["eq2"] if sf1["g1"] > sf1["g2"] else (sf1["eq1"] if sf1["g1"] < sf1["g2"] else st.session_state.sorteos_manuales.get("SF1_P", sf1["eq2"]))
                gan_sf2 = sf2["eq1"] if sf2["g1"] > sf2["g2"] else (sf2["eq2"] if sf2["g1"] < sf2["g2"] else st.session_state.sorteos_manuales.get("SF2", sf2["eq1"]))
                per_sf2 = sf2["eq2"] if sf2["g1"] > sf2["g2"] else (sf2["eq1"] if sf2["g1"] < sf2["g2"] else st.session_state.sorteos_manuales.get("SF2_P", sf2["eq2"]))
            else:
                gan_sf1, per_sf1, gan_sf2, per_sf2 = "Ganador SF1", "Perdedor SF1", "Ganador SF2", "Perdedor SF2"

            st.session_state.r5_partidos["3P"].update({"eq1": per_sf1, "eq2": per_sf2, "desc": f"🥉 3er y 4to Puesto: {per_sf1} VS {per_sf2}"})
            st.session_state.r5_partidos["1P"].update({"eq1": gan_sf1, "eq2": gan_sf2, "desc": f"🏆 GRAN FINAL: {gan_sf1} VS {gan_sf2}"})

    return tabla_r1_a, tabla_r1_b, tabla_r2_a, tabla_r2_b, top_a, top_b, empate_1a, empate_6a, empate_1b, empate_6b, empate_r2_a, empate_r2_b

t_r1_a, t_r1_b, t_r2_a, t_r2_b, orden_a, orden_b, e_1a, e_6a, e_1b, e_6b, e_r2_a, e_r2_b = actualizar_todo_el_torneo()

# --- 4. INTERFAZ GRÁFICA ---
st.markdown("### ⚽ Campeonato Relámpago Forjadores - Casino de Policía")

with st.expander("📜 Ver Reglamento de Desempate en Fases de Grupos"):
    st.markdown("""
    **ORDEN DE PRELACIÓN OFICIAL:**
    1. **Puntos (PTS)**
    2. **Diferencia de Goles (DG)**
    3. **Goles a Favor (GF)**
    4. **Iniciativa Ofensiva:** Equipo que anotó el 1er Gol del partido más veces.
    5. **Fair Play:** Equipo con MENOS puntos disciplinarios (TA = 1 pt | TR = 3 pts).
    6. **Último Ratio:** Sorteo de Mesa.
    """)

fases = st.sidebar.radio("Navegación General:", ["1️⃣ Primera Rueda", "2️⃣ Segunda Rueda (Repechaje)", "3️⃣ Etapas Eliminatorias"])

def mostrar_partido_visor(p):
    st.markdown(f"<h3 style='text-align: center;'>{p['g1']} - {p['g2']}</h3>", unsafe_allow_html=True)
    st.markdown(f"**⚽ 1er gol:** {p['primer_gol']} | **Estado:** {'✅ Finalizado' if p['fin'] else '⏳ En Juego'}")
    if "ta1" in p:
        st.markdown(f"**{p['eq1']}:** 🟨 {p['ta1']} 🟥 {p['tr1']} | **{p['eq2']}:** 🟨 {p['ta2']} 🟥 {p['tr2']}")

if fases == "1️⃣ Primera Rueda":
    st.header("📋 Primera Rueda")
    col_c1, col_c2 = st.columns(2)
    
    with col_c1:
        st.subheader("🏟️ CANCHA 1")
        for p in st.session_state.r1_partidos:
            if p["cancha"] == "Cancha 1":
                with st.expander(f"{p['eq1']} vs {p['eq2']}", expanded=True):
                    if st.session_state.es_admin:
                        c_g1, _, c_g2 = st.columns([2, 1, 2])
                        p["g1"] = c_g1.number_input(f"Goles {p['eq1']}", min_value=0, step=1, key=f"g1_{p['id']}", value=p["g1"])
                        p["g2"] = c_g2.number_input(f"Goles {p['eq2']}", min_value=0, step=1, key=f"g2_{p['id']}", value=p["g2"])
                        p["primer_gol"] = st.selectbox(f"⚽ 1er gol", ["Ninguno", p["eq1"], p["eq2"]], key=f"pg_{p['id']}", index=["Ninguno", p["eq1"], p["eq2"]].index(p["primer_gol"]))
                        c_t1, _, c_t2 = st.columns([2, 1, 2])
                        p["ta1"] = c_t1.number_input(f"🟨 TA {p['eq1']}", min_value=0, step=1, key=f"ta1_{p['id']}", value=p["ta1"])
                        p["tr1"] = c_t1.number_input(f"🟥 TR {p['eq1']}", min_value=0, step=1, key=f"tr1_{p['id']}", value=p["tr1"])
                        p["ta2"] = c_t2.number_input(f"🟨 TA {p['eq2']}", min_value=0, step=1, key=f"ta2_{p['id']}", value=p["ta2"])
                        p["tr2"] = c_t2.number_input(f"🟥 TR {p['eq2']}", min_value=0, step=1, key=f"tr2_{p['id']}", value=p["tr2"])
                        p["fin"] = st.checkbox("Finalizar Partido", key=f"fin_{p['id']}", value=p['fin'])
                    else:
                        mostrar_partido_visor(p)
                    
    with col_c2:
        st.subheader("🏟️ CANCHA 2")
        for p in st.session_state.r1_partidos:
            if p["cancha"] == "Cancha 2":
                with st.expander(f"{p['eq1']} vs {p['eq2']}", expanded=True):
                    if st.session_state.es_admin:
                        c_g1, _, c_g2 = st.columns([2, 1, 2])
                        p["g1"] = c_g1.number_input(f"Goles {p['eq1']}", min_value=0, step=1, key=f"g1_{p['id']}", value=p["g1"])
                        p["g2"] = c_g2.number_input(f"Goles {p['eq2']}", min_value=0, step=1, key=f"g2_{p['id']}", value=p["g2"])
                        p["primer_gol"] = st.selectbox(f"⚽ 1er gol", ["Ninguno", p["eq1"], p["eq2"]], key=f"pg_{p['id']}", index=["Ninguno", p["eq1"], p["eq2"]].index(p["primer_gol"]))
                        c_t1, _, c_t2 = st.columns([2, 1, 2])
                        p["ta1"] = c_t1.number_input(f"🟨 TA {p['eq1']}", min_value=0, step=1, key=f"ta1_{p['id']}", value=p["ta1"])
                        p["tr1"] = c_t1.number_input(f"🟥 TR {p['eq1']}", min_value=0, step=1, key=f"tr1_{p['id']}", value=p["tr1"])
                        p["ta2"] = c_t2.number_input(f"🟨 TA {p['eq2']}", min_value=0, step=1, key=f"ta2_{p['id']}", value=p["ta2"])
                        p["tr2"] = c_t2.number_input(f"🟥 TR {p['eq2']}", min_value=0, step=1, key=f"tr2_{p['id']}", value=p["tr2"])
                        p["fin"] = st.checkbox("Finalizar Partido", key=f"fin_{p['id']}", value=p['fin'])
                    else:
                        mostrar_partido_visor(p)

    st.markdown("---")
    if st.session_state.es_admin:
        col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
        with col_btn2:
            if st.button("📊 GENERAR TABLAS DE LA 1.ª RUEDA", use_container_width=True):
                st.session_state.tablas_r1_generadas = True
                st.rerun()
            
    if st.session_state.tablas_r1_generadas:
        st.markdown("### 🏆 Resumen Oficial - Primera Rueda")
        col_res1, col_res2 = st.columns(2)
        with col_res1:
            st.success(f"👑 **Clasificado Directo (Serie A):** {orden_a[0]}")
            st.error(f"❌ **Eliminado (Serie A):** {orden_a[-1]}")
        with col_res2:
            st.success(f"👑 **Clasificado Directo (Serie B):** {orden_b[0]}")
            st.error(f"❌ **Eliminado (Serie B):** {orden_b[-1]}")
            
        st.subheader("📊 Tablas de Posiciones Generadas")
        st.dataframe(t_r1_a, use_container_width=True)
        if e_1a:
            if st.session_state.es_admin:
                st.warning("⚠️ Empate Absoluto por el 1.er puesto.")
                op1_a = st.selectbox("Ganador del sorteo Serie A:", [t_r1_a.index[0], t_r1_a.index[1]], key="sort_1a")
                if st.button("Confirmar 1er Puesto"): st.session_state.sorteos_manuales["S_R1_A_1P"] = op1_a; st.rerun()
            elif "S_R1_A_1P" in st.session_state.sorteos_manuales: st.info(f"🏆 Ganador por sorteo/reglamento: {st.session_state.sorteos_manuales['S_R1_A_1P']}")
        
        if e_6a:
            if st.session_state.es_admin:
                st.warning("⚠️ Empate Absoluto por eliminación.")
                op6_a = st.selectbox("Eliminado por sorteo Serie A:", [t_r1_a.index[4], t_r1_a.index[5]], key="sort_6a")
                if st.button("Confirmar Eliminado A"): st.session_state.sorteos_manuales["S_R1_A_ELIM"] = op6_a; st.rerun()
            elif "S_R1_A_ELIM" in st.session_state.sorteos_manuales: st.error(f"❌ Eliminado por sorteo: {st.session_state.sorteos_manuales['S_R1_A_ELIM']}")

        st.dataframe(t_r1_b, use_container_width=True)
        if e_1b:
            if st.session_state.es_admin:
                st.warning("⚠️ Empate Absoluto por el 1.er puesto.")
                op1_b = st.selectbox("Ganador del sorteo Serie B:", [t_r1_b.index[0], t_r1_b.index[1]], key="sort_1b")
                if st.button("Confirmar 1er Puesto B"): st.session_state.sorteos_manuales["S_R1_B_1P"] = op1_b; st.rerun()
            elif "S_R1_B_1P" in st.session_state.sorteos_manuales: st.info(f"🏆 Ganador por sorteo/reglamento: {st.session_state.sorteos_manuales['S_R1_B_1P']}")
        
        if e_6b:
            if st.session_state.es_admin:
                st.warning("⚠️ Empate Absoluto por eliminación.")
                op6_b = st.selectbox("Eliminado por sorteo Serie B:", [t_r1_b.index[4], t_r1_b.index[5]], key="sort_6b")
                if st.button("Confirmar Eliminado B"): st.session_state.sorteos_manuales["S_R1_B_ELIM"] = op6_b; st.rerun()
            elif "S_R1_B_ELIM" in st.session_state.sorteos_manuales: st.error(f"❌ Eliminado por sorteo: {st.session_state.sorteos_manuales['S_R1_B_ELIM']}")

elif fases == "2️⃣ Segunda Rueda (Repechaje)":
    st.header("🔄 Repechaje con Equipos Intercalados")
    if st.session_state.tablas_r1_generadas:
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("🏟️ Cancha 1 (Nueva Serie A)")
            for k, v in st.session_state.r2_partidos.items():
                if "A_" in k:
                    with st.expander(v["desc"], expanded=True):
                        if st.session_state.es_admin:
                            c_g1, _, c_g2 = st.columns([2, 1, 2])
                            v["g1"] = c_g1.number_input(f"Goles {v['eq1']}", min_value=0, step=1, key=f"g1_{k}", value=v['g1'])
                            v["g2"] = c_g2.number_input(f"Goles {v['eq2']}", min_value=0, step=1, key=f"g2_{k}", value=v['g2'])
                            v["primer_gol"] = st.selectbox(f"⚽ 1er gol:", ["Ninguno", v["eq1"], v["eq2"]], key=f"pg_{k}", index=["Ninguno", v["eq1"], v["eq2"]].index(v.get("primer_gol", "Ninguno")))
                            c_t1, _, c_t2 = st.columns([2, 1, 2])
                            v["ta1"] = c_t1.number_input(f"🟨 TA {v['eq1']}", min_value=0, step=1, key=f"ta1_{k}", value=v.get('ta1', 0))
                            v["tr1"] = c_t1.number_input(f"🟥 TR {v['eq1']}", min_value=0, step=1, key=f"tr1_{k}", value=v.get('tr1', 0))
                            v["ta2"] = c_t2.number_input(f"🟨 TA {v['eq2']}", min_value=0, step=1, key=f"ta2_{k}", value=v.get('ta2', 0))
                            v["tr2"] = c_t2.number_input(f"🟥 TR {v['eq2']}", min_value=0, step=1, key=f"tr2_{k}", value=v.get('tr2', 0))
                            v["fin"] = st.checkbox("Finalizar", key=f"fin_{k}", value=v['fin'])
                        else:
                            mostrar_partido_visor(v)
        with col2:
            st.subheader("🏟️ Cancha 2 (Nueva Serie B)")
            for k, v in st.session_state.r2_partidos.items():
                if "B_" in k:
                    with st.expander(v["desc"], expanded=True):
                        if st.session_state.es_admin:
                            c_g1, _, c_g2 = st.columns([2, 1, 2])
                            v["g1"] = c_g1.number_input(f"Goles {v['eq1']}", min_value=0, step=1, key=f"g1_{k}", value=v['g1'])
                            v["g2"] = c_g2.number_input(f"Goles {v['eq2']}", min_value=0, step=1, key=f"g2_{k}", value=v['g2'])
                            v["primer_gol"] = st.selectbox(f"⚽ 1er gol:", ["Ninguno", v["eq1"], v["eq2"]], key=f"pg_{k}", index=["Ninguno", v["eq1"], v["eq2"]].index(v.get("primer_gol", "Ninguno")))
                            c_t1, _, c_t2 = st.columns([2, 1, 2])
                            v["ta1"] = c_t1.number_input(f"🟨 TA {v['eq1']}", min_value=0, step=1, key=f"ta1_{k}", value=v.get('ta1', 0))
                            v["tr1"] = c_t1.number_input(f"🟥 TR {v['eq1']}", min_value=0, step=1, key=f"tr1_{k}", value=v.get('tr1', 0))
                            v["ta2"] = c_t2.number_input(f"🟨 TA {v['eq2']}", min_value=0, step=1, key=f"ta2_{k}", value=v.get('ta2', 0))
                            v["tr2"] = c_t2.number_input(f"🟥 TR {v['eq2']}", min_value=0, step=1, key=f"tr2_{k}", value=v.get('tr2', 0))
                            v["fin"] = st.checkbox("Finalizar", key=f"fin_{k}", value=v['fin'])
                        else:
                            mostrar_partido_visor(v)

        st.markdown("---")
        if st.session_state.es_admin:
            if st.button("📊 GENERAR TABLAS DE LA 2.ª RUEDA", use_container_width=True):
                st.session_state.tablas_r2_generadas = True
                st.rerun()

        if st.session_state.tablas_r2_generadas:
            col_t1, col_t2 = st.columns(2)
            with col_t1:
                st.subheader("📊 Posiciones A")
                st.dataframe(t_r2_a, use_container_width=True)
                if len(t_r2_a) > 0: st.error(f"❌ Eliminado de la Rueda 2: **{t_r2_a.index[-1]}**")
                if e_r2_a:
                    if st.session_state.es_admin:
                        st.warning("⚠️ Empate Absoluto en eliminación.")
                        op_el_a = st.selectbox("Eliminado por sorteo A:", [t_r2_a.index[2], t_r2_a.index[3]], key="sr2_a")
                        if st.button("Confirmar Eliminado A"): st.session_state.sorteos_manuales["S_R2_A_ELIM"] = op_el_a; st.rerun()
                    elif "S_R2_A_ELIM" in st.session_state.sorteos_manuales: st.error(f"❌ Eliminado por sorteo: {st.session_state.sorteos_manuales['S_R2_A_ELIM']}")

            with col_t2:
                st.subheader("📊 Posiciones B")
                st.dataframe(t_r2_b, use_container_width=True)
                if len(t_r2_b) > 0: st.error(f"❌ Eliminado de la Rueda 2: **{t_r2_b.index[-1]}**")
                if e_r2_b:
                    if st.session_state.es_admin:
                        st.warning("⚠️ Empate Absoluto en eliminación.")
                        op_el_b = st.selectbox("Eliminado por sorteo B:", [t_r2_b.index[2], t_r2_b.index[3]], key="sr2_b")
                        if st.button("Confirmar Eliminado B"): st.session_state.sorteos_manuales["S_R2_B_ELIM"] = op_el_b; st.rerun()
                    elif "S_R2_B_ELIM" in st.session_state.sorteos_manuales: st.error(f"❌ Eliminado por sorteo: {st.session_state.sorteos_manuales['S_R2_B_ELIM']}")
    else:
        st.info("🔒 Las tablas de la Primera Rueda aún no han sido generadas.")

elif fases == "3️⃣ Etapas Eliminatorias":
    st.header("🎯 Cuartos, Semifinal y Final")
    if st.session_state.tablas_r2_generadas:
        st.subheader("🔥 Cuartos de Final (Tercera Rueda)")
        col_q1, col_q2 = st.columns(2)
        with col_q1:
            st.subheader("🏟️ Cancha 1")
            for k in ["Q1", "Q2"]:
                v = st.session_state.r3_partidos[k]
                with st.expander(v["desc"], expanded=True):
                    if st.session_state.es_admin:
                        c_g1, _, c_g2 = st.columns([2, 1, 2])
                        v["g1"] = c_g1.number_input(f"Goles {v['eq1']}", min_value=0, step=1, key=f"g1_{k}", value=v['g1'])
                        v["g2"] = c_g2.number_input(f"Goles {v['eq2']}", min_value=0, step=1, key=f"g2_{k}", value=v['g2'])
                        v["fin"] = st.checkbox("Finalizar Encuentro", key=f"fin_{k}", value=v['fin'])
                        if v["fin"] and v["g1"] == v["g2"]:
                            gan_sorteo = st.selectbox(f"Definición Penales/Sorteo:", [v["eq1"], v["eq2"]], key=f"sorteo_{k}")
                            if st.button(f"Confirmar Ganador {k}"):
                                st.session_state.sorteos_manuales[k] = gan_sorteo
                                st.rerun()
                    else:
                        mostrar_partido_visor(v)
                    if k in st.session_state.sorteos_manuales: st.success(f"✅ Avanza: {st.session_state.sorteos_manuales[k]}")
        with col_q2:
            st.subheader("🏟️ Cancha 2")
            for k in ["Q3", "Q4"]:
                v = st.session_state.r3_partidos[k]
                with st.expander(v["desc"], expanded=True):
                    if st.session_state.es_admin:
                        c_g1, _, c_g2 = st.columns([2, 1, 2])
                        v["g1"] = c_g1.number_input(f"Goles {v['eq1']}", min_value=0, step=1, key=f"g1_{k}", value=v['g1'])
                        v["g2"] = c_g2.number_input(f"Goles {v['eq2']}", min_value=0, step=1, key=f"g2_{k}", value=v['g2'])
                        v["fin"] = st.checkbox("Finalizar Encuentro", key=f"fin_{k}", value=v['fin'])
                        if v["fin"] and v["g1"] == v["g2"]:
                            gan_sorteo = st.selectbox(f"Definición Penales/Sorteo:", [v["eq1"], v["eq2"]], key=f"sorteo_{k}")
                            if st.button(f"Confirmar Ganador {k}"):
                                st.session_state.sorteos_manuales[k] = gan_sorteo
                                st.rerun()
                    else:
                        mostrar_partido_visor(v)
                    if k in st.session_state.sorteos_manuales: st.success(f"✅ Avanza: {st.session_state.sorteos_manuales[k]}")

        st.markdown("---")
        col_sf, col_f = st.columns(2)
        with col_sf:
            st.subheader("⚡ Semifinales")
            for k, v in st.session_state.r4_partidos.items():
                with st.expander(v["desc"], expanded=True):
                    if st.session_state.es_admin:
                        c_g1, _, c_g2 = st.columns([2, 1, 2])
                        v["g1"] = c_g1.number_input(f"Goles {v['eq1']}", min_value=0, step=1, key=f"g1_{k}", value=v['g1'])
                        v["g2"] = c_g2.number_input(f"Goles {v['eq2']}", min_value=0, step=1, key=f"g2_{k}", value=v['g2'])
                        v["fin"] = st.checkbox("Finalizar Semifinal", key=f"fin_{k}", value=v['fin'])
                        if v["fin"] and v["g1"] == v["g2"]:
                            gan_s = st.selectbox("Ganador por penales/sorteo:", [v["eq1"], v["eq2"]], key=f"s_{k}")
                            per_s = v["eq2"] if gan_s == v["eq1"] else v["eq1"]
                            if st.button(f"Confirmar {k}"):
                                st.session_state.sorteos_manuales[k] = gan_s
                                st.session_state.sorteos_manuales[f"{k}_P"] = per_s
                                st.rerun()
                    else:
                        mostrar_partido_visor(v)
                    if k in st.session_state.sorteos_manuales: st.success(f"✅ A la Final: {st.session_state.sorteos_manuales[k]}")

        with col_f:
            st.subheader("🥇 Finales del Torneo")
            for k, v in st.session_state.r5_partidos.items():
                with st.expander(v["desc"], expanded=True):
                    if st.session_state.es_admin:
                        c_g1, _, c_g2 = st.columns([2, 1, 2])
                        v["g1"] = c_g1.number_input(f"Goles {v['eq1']}", min_value=0, step=1, key=f"g1_{k}", value=v['g1'])
                        v["g2"] = c_g2.number_input(f"Goles {v['eq2']}", min_value=0, step=1, key=f"g2_{k}", value=v['g2'])
                        v["fin"] = st.checkbox("Finalizar Torneo", key=f"fin_{k}", value=v['fin'])
                        if v["fin"] and v["g1"] == v["g2"]:
                            gan_f = st.selectbox("Campeón por penales:", [v["eq1"], v["eq2"]], key=f"f_{k}")
                            if st.button(f"Confirmar {k}"):
                                st.session_state.sorteos_manuales[k] = gan_f
                                st.rerun()
                    else:
                        mostrar_partido_visor(v)
                    if k in st.session_state.sorteos_manuales: st.success(f"🏆 {st.session_state.sorteos_manuales[k]} ES EL GANADOR DEFINITIVO")
    else:
        st.info("🔒 Las tablas de la Segunda Rueda aún no han sido generadas.")
