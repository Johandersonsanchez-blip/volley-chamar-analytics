# CHV_SIDEBAR_CINEMATIC_V2

import streamlit as st

st.markdown("""
<style>
/* VOLLEY_CHAMAR_CENTRAR_TARJETAS_J3 */

/* Centrar el contenido de las tarjetas personalizadas */
div[style*="border-left: 5px solid"],
div[style*="border-left: 6px solid"],
div[style*="border-top: 3px solid"] {
    text-align: center !important;
}

/* Centrar los elementos interiores */
div[style*="border-left: 5px solid"] *,
div[style*="border-left: 6px solid"] *,
div[style*="border-top: 3px solid"] * {
    text-align: center !important;
}

</style>
""", unsafe_allow_html=True)

from tablas_html import mostrar_tabla_html
from estadisticas_detalladas import mostrar_estadisticas_detalladas
from pathlib import Path
from panel_rendimiento import mostrar_panel_rendimiento
import streamlit as st
import sqlite3
import hmac

st.set_page_config(
    page_title="Volley Chamar",
    page_icon="🏐",
    layout="wide"
)


# CHV_SIDEBAR_ESPACIO_V4
st.markdown("""
<style>

section[data-testid="stSidebar"]
[data-testid="stSidebarHeader"] {
    padding-bottom: 0 !important;
    min-height: 2rem !important;
}

section[data-testid="stSidebar"]
[data-testid="stSidebarUserContent"] {
    padding-top: 0 !important;
}

section[data-testid="stSidebar"]
[data-testid="stSidebarContent"] {
    padding-top: 0 !important;
}

section[data-testid="stSidebar"]
[data-testid="stVerticalBlock"] > div:first-child {
    margin-top: 0 !important;
}

</style>
""", unsafe_allow_html=True)



# CHV_SIDEBAR_REFINAMIENTO_V3
st.markdown("""
<style>

/* Reducir espacio superior */
section[data-testid="stSidebar"]
[data-testid="stSidebarUserContent"] {
    padding-top: 1rem !important;
}

/* Botones de navegación a ancho completo */
section[data-testid="stSidebar"]
[data-testid="stRadio"] {
    width: 100% !important;
}

section[data-testid="stSidebar"]
[data-testid="stRadio"]
[role="radiogroup"] {
    width: 100% !important;
    align-items: stretch !important;
}

section[data-testid="stSidebar"]
[data-testid="stRadio"]
label {
    width: 100% !important;
    min-height: 52px !important;
    box-sizing: border-box !important;
}

/* Acceso administrador en una sola línea */
section[data-testid="stSidebar"]
[data-testid="stExpander"] summary p {
    white-space: nowrap !important;
    font-size: 12px !important;
}

section[data-testid="stSidebar"]
[data-testid="stExpander"] summary {
    padding: 10px 8px !important;
}

</style>
""", unsafe_allow_html=True)



# CHV_SIDEBAR_CINEMATIC_V1

import base64 as _chv_base64
from pathlib import Path as _chv_Path

_chv_logo = _chv_base64.b64encode(
    (_chv_Path(__file__).resolve().parent /
     "assets/escudo_chamar.png").read_bytes()
).decode("ascii")

st.sidebar.markdown("""
<style>

/* FONDO CINEMATOGRÁFICO */

[data-testid="stSidebar"] {
    background:
        radial-gradient(
            ellipse at 0% 0%,
            rgba(255, 215, 0, 0.10),
            transparent 42%
        ),
        linear-gradient(
            160deg,
            #181a20 0%,
            #0c0e12 55%,
            #08090c 100%
        ) !important;

    border-right: 1px solid rgba(255,215,0,0.20);
}

[data-testid="stSidebar"] [data-testid="stSidebarContent"] {
    background: transparent !important;
}

/* CABECERA */

.chv-sidebar-brand {
    text-align: center;
    padding: 22px 0 25px;
    border-bottom: 1px solid rgba(255,215,0,0.22);
    margin-bottom: 12px;
}

.chv-sidebar-brand img {
    width: 82px;
    height: auto;
    filter: drop-shadow(
        0 0 15px rgba(255,215,0,0.25)
    );
    margin-bottom: 15px;
}

.chv-brand-title {
    font-size: 29px;
    font-weight: 900;
    letter-spacing: 3px;
    color: #ffffff;
    line-height: 1.1;
}

.chv-brand-subtitle {
    color: #ffd700;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 5px;
    margin-top: 7px;
}

.chv-brand-season {
    color: #a3a6ae;
    font-size: 10px;
    letter-spacing: 1.5px;
    margin-top: 20px;
    line-height: 1.8;
}

/* MENÚ DE NAVEGACIÓN */

[data-testid="stSidebar"] [data-testid="stRadio"]
[role="radiogroup"] {
    gap: 8px;
}

[data-testid="stSidebar"] [data-testid="stRadio"]
[role="radiogroup"] > label {

    min-height: 48px;
    padding: 12px 15px !important;
    border-radius: 7px;
    border: 1px solid transparent;
    background: rgba(255,255,255,0.025);
    cursor: pointer;
    transition: all 0.20s ease;
}

/* OCULTAR CÍRCULOS ORIGINALES */

[data-testid="stSidebar"] [data-testid="stRadio"]
[role="radiogroup"] > label > div:first-child {
    display: none !important;
}

/* EFECTO HOVER */

[data-testid="stSidebar"] [data-testid="stRadio"]
[role="radiogroup"] > label:hover {
    background: rgba(255,215,0,0.07);
    border-color: rgba(255,215,0,0.25);
    transform: translateX(3px);
}

/* OPCIÓN SELECCIONADA */

[data-testid="stSidebar"] [data-testid="stRadio"]
[role="radiogroup"] > label:has(input:checked) {

    background: linear-gradient(
        90deg,
        rgba(255,215,0,0.19),
        rgba(255,215,0,0.025)
    );

    border: 1px solid rgba(255,215,0,0.28);
    border-left: 3px solid #ffd700;

    box-shadow:
        0 0 16px rgba(255,215,0,0.06);
}

[data-testid="stSidebar"] [data-testid="stRadio"]
[role="radiogroup"] > label p {
    color: #c4c7ce !important;
    font-size: 14px;
    font-weight: 600;
}

[data-testid="stSidebar"] [data-testid="stRadio"]
[role="radiogroup"] > label:has(input:checked) p {
    color: #ffd700 !important;
    font-weight: 800;
}

/* ICONOS DE NAVEGACIÓN */

[data-testid="stSidebar"] [data-testid="stRadio"]
[role="radiogroup"] > label p::before {
    display: inline-block;
    width: 30px;
    color: #ffd700;
    font-size: 19px;
}

[data-testid="stSidebar"] [data-testid="stRadio"]
label:nth-child(1) p::before {
    content: "⌂";
}

[data-testid="stSidebar"] [data-testid="stRadio"]
label:nth-child(2) p::before {
    content: "◈";
}

[data-testid="stSidebar"] [data-testid="stRadio"]
label:nth-child(3) p::before {
    content: "▦";
}

[data-testid="stSidebar"] [data-testid="stRadio"]
label:nth-child(4) p::before {
    content: "♟";
}

[data-testid="stSidebar"] [data-testid="stRadio"]
label:nth-child(5) p::before {
    content: "◎";
}

[data-testid="stSidebar"] [data-testid="stRadio"]
label:nth-child(6) p::before {
    content: "▥";
}

/* ACCESO ADMINISTRADOR */

[data-testid="stSidebar"] [data-testid="stExpander"] {
    background: rgba(255,255,255,0.025);
    border: 1px solid rgba(255,215,0,0.18);
    border-radius: 8px;
}

[data-testid="stSidebar"] hr {
    border-color: rgba(255,215,0,0.12);
}


/* CHV_SIDEBAR_CINEMATIC_V2 */

[data-testid="stSidebar"] .chv-sidebar-brand {
    padding: 8px 0 16px;
    margin-bottom: 0;
}

[data-testid="stSidebar"] .chv-sidebar-brand img {
    width: 68px;
    margin-bottom: 9px;
}

[data-testid="stSidebar"] .chv-brand-title {
    font-size: 27px;
    letter-spacing: 4px;
}

[data-testid="stSidebar"] .chv-brand-subtitle {
    font-size: 11px;
    margin-top: 5px;
}

[data-testid="stSidebar"] .chv-brand-season {
    margin-top: 13px;
    font-size: 9px;
    line-height: 1.7;
}

[data-testid="stSidebar"] [data-testid="stRadio"] {
    width: 100% !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"]
[role="radiogroup"] {
    width: 100% !important;
    align-items: stretch !important;
    gap: 6px !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"]
[role="radiogroup"] > label {
    width: 100% !important;
    box-sizing: border-box !important;
    min-height: 44px;
    margin: 0 !important;
    padding: 10px 14px !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"]
[role="radiogroup"] > label:hover {
    transform: none !important;
    background: rgba(255,215,0,0.08);
}

[data-testid="stSidebar"] [data-testid="stRadio"]
[data-testid="stWidgetLabel"] p {
    color: #92969f !important;
    font-size: 10px !important;
    font-weight: 800 !important;
    letter-spacing: 2.5px;
    text-transform: uppercase;
}

[data-testid="stSidebar"] [data-testid="stRadio"]
[data-testid="stWidgetLabel"] p::before {
    content: none !important;
}

[data-testid="stSidebar"] [data-testid="stExpander"] {
    background: rgba(255,255,255,0.015);
    border: 1px solid rgba(255,215,0,0.12);
    border-radius: 7px;
}

[data-testid="stSidebar"] hr {
    margin: 8px 0 !important;
}

</style>
""", unsafe_allow_html=True)

st.sidebar.markdown(
    f"""
    <div class="chv-sidebar-brand">
        <img src="data:image/png;base64,{_chv_logo}">
        <div class="chv-brand-title">CHV</div>
        <div class="chv-brand-subtitle">ANALYTICS</div>
        <div class="chv-brand-season">
            PRIMERA DIVISIÓN NACIONAL<br>
            TEMPORADA 2026 / 2027
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

# FIN CHV_SIDEBAR_CINEMATIC_V1\n


# CHV_SIDEBAR_CENTRADO_V1
st.markdown("""
<style>

section[data-testid="stSidebar"] div[data-testid="stElementContainer"]:has([data-testid="stRadio"]),
section[data-testid="stSidebar"] div[data-testid="stRadio"],
section[data-testid="stSidebar"] div[role="radiogroup"] {
    width: 100% !important;
    min-width: 0 !important;
    max-width: none !important;
    align-self: stretch !important;
    box-sizing: border-box !important;
}

section[data-testid="stSidebar"] div[role="radiogroup"] {
    display: flex !important;
    flex-direction: column !important;
    align-items: stretch !important;
}

section[data-testid="stSidebar"] div[role="radiogroup"] > label {
    display: flex !important;
    flex-direction: row !important;
    flex-wrap: nowrap !important;
    align-items: center !important;
    justify-content: center !important;
    width: 100% !important;
    max-width: none !important;
    margin-left: 0 !important;
    margin-right: 0 !important;
    box-sizing: border-box !important;
}

section[data-testid="stSidebar"] div[role="radiogroup"] > label p {
    white-space: nowrap !important;
}

section[data-testid="stSidebar"] [data-testid="stRadio"] [data-testid="stWidgetLabel"] {
    width: 100% !important;
    justify-content: center !important;
    text-align: center !important;
}

section[data-testid="stSidebar"] [data-testid="stRadio"] [data-testid="stWidgetLabel"]::before {
    display: block !important;
    width: 100% !important;
    text-align: center !important;
}

section[data-testid="stSidebar"] [data-testid="stExpander"] {
    width: 100% !important;
    box-sizing: border-box !important;
}





/* CHV - ALINEACION UNIFORME ICONOS Y TEXTOS */

section[data-testid="stSidebar"] div[role="radiogroup"] > label {
    display: flex !important;
    flex-direction: row !important;
    align-items: center !important;
    justify-content: flex-start !important;
    flex-wrap: nowrap !important;
    padding-left: 18% !important;
    padding-right: 8px !important;
    gap: 12px !important;
    width: 100% !important;
    box-sizing: border-box !important;
}

section[data-testid="stSidebar"] div[role="radiogroup"] > label::before {
    width: 24px !important;
    min-width: 24px !important;
    flex: 0 0 24px !important;
    text-align: center !important;
    margin: 0 !important;
}

section[data-testid="stSidebar"] div[role="radiogroup"] > label [data-testid="stMarkdownContainer"] {
    text-align: left !important;
    flex: 1 !important;
    margin: 0 !important;
}

section[data-testid="stSidebar"] div[role="radiogroup"] > label p {
    text-align: left !important;
    white-space: nowrap !important;
    margin: 0 !important;
}

</style>
""", unsafe_allow_html=True)
# FIN CHV_SIDEBAR_CENTRADO_V1




# CHV_SIDEBAR_MARGEN_V5
st.markdown("""
<style>

section[data-testid="stSidebar"] .chv-sidebar-brand {
    margin-top: -85px !important;
    padding-top: 0 !important;
}

</style>
""", unsafe_allow_html=True)




st.markdown('\n<style>\n/* VOLLEY CHAMAR - AJUSTE ESPACIO SUPERIOR */\n\n[data-testid="stMainBlockContainer"],\n.block-container {\n    padding-top: 2.5rem !important;\n}\n\n</style>\n', unsafe_allow_html=True)
if "admin_autenticado" not in st.session_state:
    st.session_state["admin_autenticado"] = False

# Base de datos
def es_version_publica():
    import os
    return os.environ.get("VOLLEY_PUBLICO") == "1"


def conectar():
    if es_version_publica():
        ruta = Path("volley_chamar_publica.db").resolve()
        return sqlite3.connect(
            ruta.as_uri() + "?mode=ro",
            uri=True
        )

    return sqlite3.connect("volley_chamar.db")


def preparar_base_datos():
    with conectar() as conexion:
        conexion.execute("""
            CREATE TABLE IF NOT EXISTS equipos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL UNIQUE
            )
        """)

        conexion.execute("""
            CREATE TABLE IF NOT EXISTS temporadas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                equipo_id INTEGER NOT NULL,
                UNIQUE(nombre, equipo_id)
            )
        """)

        conexion.execute("""
            CREATE TABLE IF NOT EXISTS jugadores (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                posicion TEXT NOT NULL,
                dorsal INTEGER NOT NULL,
                temporada_id INTEGER NOT NULL
            )
        """)

        conexion.execute("""
            CREATE TABLE IF NOT EXISTS partidos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                temporada_id INTEGER NOT NULL,
                rival TEXT NOT NULL,
                fecha TEXT NOT NULL,
                resultado TEXT NOT NULL
            )
        """)



if not es_version_publica():
    preparar_base_datos()




# Seguridad: la versión pública nunca tiene privilegios administrativos.
if es_version_publica():
    st.session_state["admin_autenticado"] = False


st.markdown("""
<style>
/* CHV AJUSTE MARGEN PRINCIPAL V1 */

[data-testid="stMainBlockContainer"] {
    padding-top: 3rem !important;
}

</style>
""", unsafe_allow_html=True)

menu = st.sidebar.radio(
    "NAVEGACIÓN",
    ["Inicio", "Equipos", "Cuerpo técnico", "Temporadas", "Jugadores", "Partidos", "Estadísticas"]
)

if not es_version_publica():
    # Acceso de administrador
    st.sidebar.divider()

    if not st.session_state["admin_autenticado"]:
        with st.sidebar.expander("🔐 Acceso administrador"):
            with st.form("formulario_login"):
                password = st.text_input(
                    "Contraseña",
                    type="password"
                )

                iniciar = st.form_submit_button("Iniciar sesión")

                if iniciar:
                    if hmac.compare_digest(
                        password,
                        st.secrets["ADMIN_PASSWORD"]
                    ):
                        st.session_state["admin_autenticado"] = True
                        st.rerun()
                    else:
                        st.error("Contraseña incorrecta")

    else:
        st.sidebar.success("🔓 Modo administrador")

        if st.sidebar.button("Cerrar sesión"):
            st.session_state["admin_autenticado"] = False
            st.rerun()




if menu == "Inicio":
    st.markdown("""
    <style>
    /* CHV_ELIMINAR_ESPACIOS_CSS_V1 */

    [data-testid="stMainBlockContainer"]
    [data-testid="stElementContainer"]:has(style):not(:has(.chamar-hero)):not(:has([data-testid="stMarkdownContainer"] > :not(style))) {
        display: none !important;
    }

    [data-testid="stMainBlockContainer"] {
        padding-top: 3rem !important;
    }

    .chamar-hero {
        margin-top: 0 !important;
    }

    </style>
    """, unsafe_allow_html=True)
    import base64
    import textwrap

    with open("assets/equipo_chamar.png", "rb") as imagen:
        imagen_base64 = base64.b64encode(imagen.read()).decode()

    st.markdown(
        textwrap.dedent("""
        <style>
        .chamar-hero {
            position: relative;
            min-height: 540px;
            border-radius: 14px;
            overflow: hidden;
            background-image:
                linear-gradient(
                    90deg,
                    rgba(0,0,0,0.92) 0%,
                    rgba(0,0,0,0.65) 38%,
                    rgba(0,0,0,0.15) 100%
                ),
                linear-gradient(
                    0deg,
                    rgba(10,10,10,1) 0%,
                    rgba(10,10,10,0) 55%
                ),
                url("data:image/png;base64,IMAGEN_BASE64");

            background-size: cover;
            background-position: center;
            display: flex;
            align-items: center;
            padding: 48px;
        }

        .chamar-hero-content {
            position: relative;
            z-index: 2;
            max-width: 650px;
        }

        .chamar-eyebrow {
            color: #F5D000;
            font-size: 13px;
            font-weight: 700;
            letter-spacing: 3px;
            margin-bottom: 22px;
        }

        .chamar-title {
            color: #FFFFFF;
            font-size: clamp(48px, 6vw, 90px);
            font-weight: 900;
            line-height: 0.95;
            letter-spacing: -2px;
            margin: 0 0 26px 0;
        }

        .chamar-subtitle {
            color: #E5E5E5;
            font-size: 19px;
            line-height: 1.6;
            max-width: 430px;
        }

        .chamar-line {
            width: 70px;
            height: 4px;
            background: #F5D000;
            margin-top: 32px;
        }

        .chamar-season {
            margin-top: 24px;
            color: #F5D000;
            font-size: 14px;
            font-weight: 700;
            letter-spacing: 2px;
        }

        @media (max-width: 700px) {
            .chamar-hero {
                min-height: 480px;
                padding: 26px;
                background-position: center;
            }

            .chamar-subtitle {
                font-size: 16px;
            }
        }
        </style>

        <div class="chamar-hero">
            <div class="chamar-hero-content">

                <div class="chamar-eyebrow">
                    CHAMARTÍN VERGARA · VOLEIBOL
                </div>

                <h1 class="chamar-title">
                    VOLLEY<br>CHAMAR
                </h1>

                <div class="chamar-subtitle">
                    El partido termina.<br>
                    El análisis continúa.
                </div>

                <div class="chamar-line"></div>

                <div class="chamar-season">
                    TEMPORADA 2026/2027
                </div>

            </div>
        </div>
        """).replace("IMAGEN_BASE64", imagen_base64).replace("\n        <", "\n<").replace("\n            <", "\n<").replace("\n                <", "\n<").replace("\n    <", "\n<"),
        unsafe_allow_html=True
    )

    st.markdown("### 📊 Centro de rendimiento")
    st.caption("Estadísticas, resultados y evolución del equipo.")

    # Estadísticas reales de la temporada 2026/2027
    with conectar() as conexion:
        temporada = conexion.execute(
            "SELECT id FROM temporadas WHERE nombre = ?",
            ("2026/2027",)
        ).fetchone()

        partidos = []

        if temporada:
            partidos = conexion.execute(
                """
                SELECT jornada, rival, fecha, resultado
                FROM partidos
                WHERE temporada_id = ?
                ORDER BY fecha DESC, jornada DESC
                """,
                (temporada[0],)
            ).fetchall()

    victorias = 0
    derrotas = 0
    partidos_validos = []

    for jornada, rival, fecha, resultado in partidos:
        try:
            sets_favor, sets_contra = map(int, resultado.split("-"))
        except (ValueError, AttributeError):
            continue

        partidos_validos.append((jornada, rival, fecha, resultado))

        if sets_favor > sets_contra:
            victorias += 1
        elif sets_favor < sets_contra:
            derrotas += 1

    total = len(partidos_validos)
    porcentaje = (victorias / total * 100) if total else 0

    # Tarjetas personalizadas del Centro de rendimiento
    st.markdown("""
    <style>
    .chamar-stats {
        display: grid;
        grid-template-columns: repeat(4, minmax(0, 1fr));
        gap: 16px;
        margin: 24px 0 32px 0;
    }

    .chamar-stat-card {
        background: linear-gradient(145deg, #202126, #15161B);
        border: 1px solid #35363C;
        border-top: 3px solid #F5D000;
        border-radius: 12px;
        padding: 24px 20px;
        min-width: 0;
    }

    .chamar-stat-label {
        color: #B8B8BE;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 1.3px;
        margin-bottom: 18px;
    }

    
/* CHAMAR_CENTRADO_RESUMEN_V1 */
.chamar-stat-card {
    display: flex;
    flex-direction: column;
}

.chamar-stat-value {
    text-align: center;
    width: 100%;
    margin-top: auto;
    margin-bottom: auto;
}

.chamar-stat-value {
        color: #FFFFFF;
        font-size: clamp(30px, 3.5vw, 48px);
        font-weight: 800;
        line-height: 1;
    }

    @media (max-width: 900px) {
        .chamar-stats {
            grid-template-columns: repeat(2, minmax(0, 1fr));
        }
    }

    @media (max-width: 480px) {
        .chamar-stats {
            grid-template-columns: 1fr;
        }
    }
    </style>
    """, unsafe_allow_html=True)

    tarjetas = [
        ("🏐 PARTIDOS", str(total)),
        ("🏆 VICTORIAS", str(victorias)),
        ("❌ DERROTAS", str(derrotas)),
        ("📈 WIN RATE", f"{porcentaje:.0f}%"),
    ]

    contenido_tarjetas = "".join(
        '<div class="chamar-stat-card">'
        '<div class="chamar-stat-label">' + etiqueta + '</div>'
        '<div class="chamar-stat-value">' + valor + '</div>'
        '</div>'
        for etiqueta, valor in tarjetas
    )

    st.markdown(
        '<div class="chamar-stats">' + contenido_tarjetas + '</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### 📊 Resumen de temporada")

    if partidos_validos:
        from datetime import datetime
        from html import escape

        jornada, rival, fecha, resultado = partidos_validos[0]

        sets_favor, sets_contra = map(int, resultado.split("-"))

        if sets_favor > sets_contra:
            estado = "VICTORIA"
            color_estado = "#F5D000"
        else:
            estado = "DERROTA"
            color_estado = "#E85D5D"

        try:
            fecha_formateada = __import__('datetime').datetime.strptime(
                fecha, "%Y-%m-%d"
            ).strftime("%d/%m/%Y")
        except (ValueError, TypeError):
            fecha_formateada = str(fecha)

        jornada_texto = (
            str(jornada) if jornada is not None else "—"
        )

        rival_seguro = escape(str(rival))
        fecha_segura = escape(fecha_formateada)
        jornada_segura = escape(jornada_texto)

        st.markdown("""
        <style>
        .chamar-match-card {
            background: linear-gradient(135deg, #202126, #111217);
            border: 1px solid #35363C;
            border-left: 4px solid #F5D000;
            border-radius: 12px;
            padding: 32px;
            margin: 20px 0 30px;
        }

        .chamar-match-header {
            color: #F5D000;
            font-size: 12px;
            font-weight: 800;
            letter-spacing: 2px;
            margin-bottom: 28px;
        }

        .chamar-match-main {
            display: grid;
            grid-template-columns: 1fr auto 1fr;
            gap: 20px;
            align-items: center;
            text-align: center;
        }

        .chamar-team-name {
            color: #FFFFFF;
            font-size: clamp(15px, 2vw, 23px);
            font-weight: 800;
        }

        .chamar-score {
            color: #FFFFFF;
            font-size: clamp(36px, 5vw, 64px);
            font-weight: 900;
            white-space: nowrap;
        }

        .chamar-match-footer {
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 12px;
            margin-top: 28px;
            padding-top: 20px;
            border-top: 1px solid #35363C;
            color: #AFAFB6;
            font-size: 13px;
        }

        .chamar-match-status {
            font-weight: 800;
            letter-spacing: 1.5px;
        }

        @media (max-width: 600px) {
            .chamar-match-card {
                padding: 20px;
            }

            .chamar-match-main {
                gap: 8px;
            }

            .chamar-match-footer {
                flex-wrap: wrap;
            }
        }
        </style>
        """, unsafe_allow_html=True)

        tarjeta = f"""
<div class="chamar-match-card">
<div class="chamar-match-header">
ÚLTIMO ENCUENTRO · JORNADA {jornada_segura}
</div>
<div class="chamar-match-main">
<div class="chamar-team-name">CHAMARTÍN VERGARA</div>
<div class="chamar-score">{sets_favor} — {sets_contra}</div>
<div class="chamar-team-name">{rival_seguro.upper()}</div>
</div>
<div class="chamar-match-footer">
<span>{fecha_segura}</span>
<span class="chamar-match-status" style="color:{color_estado};">{estado}</span>
</div>
</div>
"""

        st.markdown(tarjeta, unsafe_allow_html=True)

    else:
        st.info("Todavía no hay partidos registrados en esta temporada.")



elif menu == "Equipos":
    st.html("""
    <div style="
        background:linear-gradient(110deg,#22232a,#15171e);
        border:1px solid #353842;
        border-left:4px solid #ffd700;
        border-radius:18px;
        padding:18px 24px;
        text-align:center;
        margin-bottom:12px;
    ">
        <div style="color:#ffd700;font-size:11px;
            font-weight:800;letter-spacing:4px;">
            CHV ANALYTICS
        </div>
        <div style="color:white;font-size:32px;
            font-weight:900;margin:6px 0;">
            TEAM CENTER
        </div>
        <div style="width:32px;height:2px;
            background:#ffd700;margin:8px auto;">
        </div>
        <div style="color:#a7a9b3;font-size:13px;">
            Equipos registrados
        </div>
    </div>
    """)

    if st.session_state["admin_autenticado"]:
        nombre = st.text_input("Nombre del equipo")

        if st.session_state["admin_autenticado"] and st.button("Registrar equipo"):
            if nombre.strip():
                try:
                    with conectar() as conexion:
                        conexion.execute(
                            "INSERT INTO equipos (nombre) VALUES (?)",
                            (nombre.strip(),)
                        )
                    st.success("Equipo registrado correctamente.")
                except sqlite3.IntegrityError:
                    st.warning("Este equipo ya existe.")
            else:
                st.warning("Introduce el nombre del equipo.")

    with conectar() as conexion:
        equipos = conexion.execute(
            "SELECT nombre FROM equipos ORDER BY nombre"
        ).fetchall()

    from html import escape as escapar_html
    import base64 as b64_equipos
    import unicodedata
    from pathlib import Path as RutaEquipo

    def normalizar_equipo(texto):
        return "".join(
            c for c in unicodedata.normalize("NFD", texto.lower())
            if unicodedata.category(c) != "Mn"
        )

    with conectar() as conexion:
        temporadas_equipos = conexion.execute("""
            SELECT equipos.nombre, temporadas.nombre
            FROM temporadas
            JOIN equipos ON equipos.id = temporadas.equipo_id
            ORDER BY temporadas.nombre DESC
        """).fetchall()

    if not equipos:
        st.info("Todavía no hay equipos registrados.")

    for equipo in equipos:
        nombre_equipo = str(equipo[0])
        es_chv = "chamartin vergara" in normalizar_equipo(nombre_equipo)

        temporadas_lista = [
            str(t) for e, t in temporadas_equipos
            if e == nombre_equipo
        ]

        temporada_equipo = (
            temporadas_lista[0] if temporadas_lista
            else "Sin temporada registrada"
        )

        escudo_html = """
            <div style="font-size:38px;color:#ffd700;">◇</div>
        """

        if es_chv:
            candidatos = [
                p for p in RutaEquipo("assets").glob("*")
                if p.is_file()
                and p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp")
                and any(x in p.stem.lower() for x in
                        ("escudo", "logo", "chv1995"))
            ]

            if candidatos:
                imagen = candidatos[0]
                mime = {
                    ".png": "image/png",
                    ".jpg": "image/jpeg",
                    ".jpeg": "image/jpeg",
                    ".webp": "image/webp"
                }[imagen.suffix.lower()]

                datos = b64_equipos.b64encode(
                    imagen.read_bytes()
                ).decode()

                escudo_html = (
                    f'<img src="data:{mime};base64,{datos}" '
                    'style="width:100%;height:100%;object-fit:contain;">'
                )

        st.html(f"""
        <div style="
            display:flex;
            align-items:center;
            flex-wrap:wrap;
            gap:24px;
            padding:24px;
            margin-bottom:12px;
            background:
                repeating-linear-gradient(
                    135deg,transparent 0px,transparent 65px,
                    #ffffff03 66px,transparent 67px
                ),
                radial-gradient(
                    ellipse at top left,#ffd70015,transparent 65%
                ),
                linear-gradient(110deg,#22232a,#15171e);
            border:1px solid #353842;
            border-left:4px solid #ffd700;
            border-radius:18px;
        ">
            <div style="
                width:105px;height:105px;
                display:flex;align-items:center;
                justify-content:center;
                flex-shrink:0;
            ">
                {escudo_html}
            </div>

            <div style="flex:1;min-width:180px;">
                <div style="
                    color:#ffd700;font-size:11px;
                    letter-spacing:3px;font-weight:800;
                ">
                    EQUIPO REGISTRADO
                </div>

                <div style="
                    color:white;font-size:30px;
                    font-weight:900;margin:8px 0;
                ">
                    {escapar_html(nombre_equipo.upper())}
                </div>

                <div style="color:#a7a9b3;font-size:13px;">
                    TEMPORADA
                </div>

                <div style="
                    color:white;font-size:17px;font-weight:700;
                ">
                    {escapar_html(temporada_equipo)}
                </div>
            </div>

            <div style="
                text-align:center;
                padding:16px 24px;
                background:#ffffff04;
                border:1px solid #353842;
                border-radius:12px;
            ">
                <div style="
                    color:#a7a9b3;font-size:10px;
                    letter-spacing:2px;font-weight:800;
                ">
                    TEMPORADAS
                </div>

                <div style="
                    color:#ffd700;font-size:32px;font-weight:900;
                ">
                    {len(temporadas_lista)}
                </div>
            </div>
        </div>
        """)


elif menu == "Cuerpo técnico":
    # CHV_STAFF_SPACING_V1
    st.html("""
    <style>
    [data-testid="stMainBlockContainer"] {
        padding-top: 1.5rem !important;
    }

    [data-testid="stMainBlockContainer"]
    [data-testid="stVerticalBlock"] {
        gap: 16px !important;
    }
    </style>
    """)
    from perfil_entrenador import mostrar_perfil_entrenador
    mostrar_perfil_entrenador()

elif menu == "Temporadas":
    st.html("""
    <div style="
        background:
            repeating-linear-gradient(
                135deg,transparent 0px,transparent 65px,
                #ffd70008 66px,transparent 67px
            ),
            radial-gradient(ellipse at top center,#ffd70015,transparent 70%),
            linear-gradient(110deg,#202127,#15171e);
        border:1px solid #353842;
        border-left:3px solid #ffd700;
        border-radius:16px;
        padding:17px 20px;
        text-align:center;
    ">
        <div style="color:#ffd700;font-size:10px;font-weight:800;letter-spacing:3.5px;">
            CHAMARTÍN VERGARA · COMPETICIÓN
        </div>
        <div style="color:white;font-size:34px;font-weight:900;">
            SEASON CENTER
        </div>
        <div style="width:38px;height:2px;background:#ffd700;margin:8px auto;"></div>
        <div style="color:#a0a4af;font-size:12px;">
            Historial competitivo del club
        </div>
    </div>
    """)

    with conectar() as conexion:
        equipos = conexion.execute(
            "SELECT id, nombre FROM equipos ORDER BY nombre"
        ).fetchall()

    if equipos:
        opciones = {nombre: identificador for identificador, nombre in equipos}

        if st.session_state["admin_autenticado"]:
            equipo = st.selectbox("Selecciona un equipo", list(opciones))
            temporada = st.text_input(
                "Nombre de la temporada",
                placeholder="2026/2027"
            )        
        
        if st.session_state["admin_autenticado"] and st.button("Registrar temporada"):
            if temporada.strip():
                try:
                    with conectar() as conexion:
                        conexion.execute(
                            "INSERT INTO temporadas (nombre, equipo_id) VALUES (?, ?)",
                            (temporada.strip(), opciones[equipo])
                        )
                    st.success("Temporada registrada correctamente.")
                except sqlite3.IntegrityError:
                    st.warning("Esta temporada ya existe para ese equipo.")
            else:
                st.warning("Introduce una temporada.")
    else:
        st.info("Primero debes registrar un equipo.")

    # CHV_SEASON_CENTER_V1
    from html import escape as _sc_escape
    import re as _sc_re

    with conectar() as conexion:
        _sc_temporadas = conexion.execute("""
            SELECT temporadas.id, equipos.nombre, temporadas.nombre
            FROM temporadas
            JOIN equipos ON equipos.id = temporadas.equipo_id
            ORDER BY temporadas.nombre DESC, equipos.nombre
        """).fetchall()

        _sc_partidos = conexion.execute("""
            SELECT temporada_id, resultado
            FROM partidos
        """).fetchall()

    st.html("""
    <style>
    .sc-card {
        background:
            repeating-linear-gradient(
                135deg,transparent 0px,transparent 65px,
                #ffd70006 66px,transparent 67px
            ),
            linear-gradient(120deg,#202229,#15171e);
        border:1px solid #353842;
        border-left:3px solid #ffd700;
        border-radius:18px;
        padding:25px;
        margin:10px 0 20px;
    }
    .sc-top {
        display:flex;
        justify-content:space-between;
        align-items:center;
        gap:15px;
        flex-wrap:wrap;
        margin-bottom:22px;
    }
    .sc-season {
        font-size:clamp(28px,4vw,46px);
        font-weight:900;
        color:#fff;
        line-height:1.1;
    }
    .sc-team {
        color:#ffd700;
        font-size:12px;
        font-weight:800;
        letter-spacing:2px;
        text-transform:uppercase;
        margin-bottom:7px;
    }
    .sc-badge {
        border:1px solid #ffd70044;
        color:#ffd700;
        background:#ffd7000b;
        padding:8px 15px;
        border-radius:20px;
        font-size:10px;
        font-weight:800;
        letter-spacing:2px;
    }
    .sc-grid {
        display:grid;
        grid-template-columns:repeat(6,minmax(0,1fr));
        gap:10px;
    }
    .sc-metric {
        background:#10121888;
        border:1px solid #353842;
        border-radius:12px;
        text-align:center;
        padding:17px 5px;
    }
    .sc-value {
        color:white;
        font-size:30px;
        font-weight:900;
        line-height:1.2;
    }
    .sc-label {
        color:#a0a4af;
        font-size:10px;
        font-weight:700;
        letter-spacing:1px;
        margin-top:7px;
    }
    .sc-progress {
        height:9px;
        border-radius:10px;
        background:#383c47;
        overflow:hidden;
        margin-top:12px;
    }
    .sc-progress-fill {
        height:100%;
        background:linear-gradient(90deg,#c9a800,#ffd700);
        border-radius:10px;
    }
    @media(max-width:850px) {
        .sc-grid {
            grid-template-columns:repeat(3,minmax(0,1fr));
        }
    }
    @media(max-width:450px) {
        .sc-grid {
            grid-template-columns:repeat(2,minmax(0,1fr));
        }
    }
    </style>
    """)

    if _sc_temporadas:
        for _sc_id, _sc_equipo, _sc_nombre in _sc_temporadas:

            _sc_v = 0
            _sc_d = 0
            _sc_sf = 0
            _sc_sc = 0

            for _sc_tid, _sc_resultado in _sc_partidos:
                if _sc_tid != _sc_id:
                    continue

                _sc_match = _sc_re.fullmatch(
                    r"\s*(\d+)\s*[-–:]\s*(\d+)\s*",
                    str(_sc_resultado or "")
                )

                if not _sc_match:
                    continue

                _sc_a, _sc_b = map(int, _sc_match.groups())

                if not (
                    (_sc_a == 3 and 0 <= _sc_b <= 2)
                    or (_sc_b == 3 and 0 <= _sc_a <= 2)
                ):
                    continue

                _sc_sf += _sc_a
                _sc_sc += _sc_b

                if _sc_a > _sc_b:
                    _sc_v += 1
                else:
                    _sc_d += 1

            _sc_total = _sc_v + _sc_d
            _sc_pct = 100 * _sc_v / _sc_total if _sc_total else 0
            _sc_pct_texto = f"{_sc_pct:.0f}%" if _sc_total else "—"

            _sc_metricas = [
                ("PARTIDOS", _sc_total, "#ffffff"),
                ("VICTORIAS", _sc_v, "#49d69a"),
                ("DERROTAS", _sc_d, "#ef7777"),
                ("% VICTORIAS", _sc_pct_texto, "#ffd700"),
                ("SETS GANADOS", _sc_sf, "#ffffff"),
                ("SETS PERDIDOS", _sc_sc, "#ffffff"),
            ]

            _sc_html = "".join(
                f"""
                <div class="sc-metric">
                    <div class="sc-value" style="color:{color}">
                        {valor}
                    </div>
                    <div class="sc-label">{etiqueta}</div>
                </div>
                """
                for etiqueta, valor, color in _sc_metricas
            )

            st.html(f"""
            <div class="sc-card">
                <div class="sc-top">
                    <div>
                        <div class="sc-team">
                            {_sc_escape(str(_sc_equipo))}
                        </div>
                        <div class="sc-season">
                            {_sc_escape(str(_sc_nombre))}
                        </div>
                    </div>
                    <div class="sc-badge">
                        TEMPORADA
                    </div>
                </div>

                <div class="sc-grid">
                    {_sc_html}
                </div>

                <div style="
                    display:flex;
                    justify-content:space-between;
                    margin-top:22px;
                    color:#a0a4af;
                    font-size:11px;
                    font-weight:700;
                    letter-spacing:1px;
                ">
                    <span>RENDIMIENTO COMPETITIVO</span>
                    <span style="color:#ffd700">
                        {_sc_pct_texto}
                    </span>
                </div>

                <div class="sc-progress">
                    <div class="sc-progress-fill"
                         style="width:{_sc_pct:.2f}%">
                    </div>
                </div>
            </div>
            """)
    else:
        st.info("Todavía no hay temporadas registradas.")


elif menu == "Jugadores":
    st.header("Gestión de jugadores")

    with conectar() as conexion:
        temporadas = conexion.execute("""
            SELECT temporadas.id, equipos.nombre, temporadas.nombre
            FROM temporadas
            JOIN equipos ON equipos.id = temporadas.equipo_id
            ORDER BY equipos.nombre, temporadas.nombre
        """).fetchall()

    if temporadas:
        opciones = {
            f"{equipo} — {temporada} (ID {identificador})": identificador
            for identificador, equipo, temporada in temporadas
        }

        seleccion = st.selectbox("Equipo y temporada", list(opciones))

        if st.session_state.get("admin_autenticado", False):
            with st.expander("➕ Registrar nuevo jugador"):
                nombre = st.text_input("Nombre del jugador")

                posicion = st.selectbox(
                    "Posición",
                    ["Colocador", "Opuesto", "Central", "Receptor", "Líbero"]
                )

                dorsal = st.number_input(
                    "Número de camiseta",
                    min_value=0,
                    max_value=99,
                    step=1
                )

                if st.session_state["admin_autenticado"] and st.button("Registrar jugador"):
                    if nombre.strip():
                        with conectar() as conexion:
                            conexion.execute(
                                """INSERT INTO jugadores
                                (nombre, posicion, dorsal, temporada_id)
                                VALUES (?, ?, ?, ?)""",
                                (nombre.strip(), posicion, dorsal, opciones[seleccion])
                            )
    
                        st.success("Jugador registrado correctamente.")
                    else:
                        st.warning("Introduce el nombre del jugador.")

        with conectar() as conexion:
            jugadores = conexion.execute(
                """SELECT nombre, posicion, dorsal
                FROM jugadores WHERE temporada_id = ?""",
                (opciones[seleccion],)
            ).fetchall()

        jugadores = [
            (str(nombre).strip(), str(posicion).strip(), dorsal)
            for nombre, posicion, dorsal in jugadores
        ]

        st.subheader("🏐 Plantilla del equipo")


        if jugadores:
            from html import escape
            import base64

            seleccion_jugador = st.selectbox(
                "Selecciona un jugador",
                range(len(jugadores)),
                format_func=lambda i: f"#{jugadores[i][2]} · {jugadores[i][0]}",
                key="perfil_jugador_seleccionado"
            )

            nombre, posicion, dorsal = jugadores[seleccion_jugador]

            nombre_seguro = escape(str(nombre))
            posicion_segura = escape(str(posicion))
            dorsal_seguro = escape(str(dorsal))

            st.markdown("""
<style>
.chamar-player-card {
    background: linear-gradient(135deg, #24252B, #111217);
    border: 1px solid #35363C;
    border-left: 5px solid #F5D000;
    border-radius: 14px;
    padding: 40px;
    margin: 25px 0;
}

.chamar-player-eyebrow {
    color: #F5D000;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 25px;
}

.chamar-player-name {
    color: white;
    font-size: clamp(28px, 4vw, 52px);
    font-weight: 900;
    line-height: 1.1;
    margin-bottom: 25px;
}

.chamar-player-info {
    display: flex;
    gap: 18px;
    flex-wrap: wrap;
}

.chamar-player-badge {
    background: #303138;
    border: 1px solid #45464D;
    border-radius: 8px;
    padding: 12px 18px;
    color: white;
    font-size: 14px;
    font-weight: 700;
}

@media (max-width: 600px) {
    .chamar-player-card {
        padding: 25px;
    }
}
</style>
""", unsafe_allow_html=True)

            # CHV1995 — Fotografías individuales
        import base64
        import mimetypes
        import unicodedata

        def normalizar_nombre(texto):
            texto = unicodedata.normalize("NFKD", texto.lower())
            return "".join(
                caracter for caracter in texto
                if not unicodedata.combining(caracter)
            ).strip()

        fotos_jugadores = {
    "leo murciano": "leo_murciano.png.jpg",

    "nano jara": "nano_jara.png.jpg",

            "daniel salido": "daniel_salido.png.jpg",
            "leo portillo": "leo_portillo.png.jpg",
            "rodrigo marchante": "rodrigo_marchante.png",
            "alex salas": "alex_salas.png.jpg",
            "christian sanchez": "christian_sanchez.png.jpeg",
            "ioritz caamano": "ioritz_caamano.png.jpg",
            "sebastian cancino": "sebastian_cancino.png.jpeg",
            "luis anton": "luis_anton.png.jpg",
            "ivan sagues": "ivan_sagues.png.jpg",
            "abel marina": "abel_marina.png.jpg",
            "marcos panero": "marcos_panero.png",
        }

        # Detectar la fotografía de Jhoy sin asumir su extensión.
        fotos_jhoy = sorted(
            ruta for ruta in Path("assets").iterdir()
            if ruta.is_file()
            and ruta.name.lower().startswith("jhoy_castillo")
            and ruta.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp")
        )

        if len(fotos_jhoy) == 1:
            fotos_jugadores["jhoy castillo"] = fotos_jhoy[0].name

            nombre_normalizado = normalizar_nombre(nombre)
            nombre_archivo = fotos_jugadores.get(nombre_normalizado)

            foto_jugador = ""

            if nombre_archivo:
                ruta_foto = Path("assets") / nombre_archivo

                if ruta_foto.is_file():
                    tipo_imagen = (
                        mimetypes.guess_type(ruta_foto.name)[0]
                        or "image/jpeg"
                    )

                    imagen_base64 = base64.b64encode(
                        ruta_foto.read_bytes()
                    ).decode("utf-8")

                    foto_jugador = (
                        f"data:{tipo_imagen};base64,{imagen_base64}"
                    )

            # CHV1995 — Encuadres individuales
            posiciones_fotos = {
                "alex salas": 15,
                "christian sánchez": 85,
                "sebastián cancino": 60,
                "ioritz caamaño": 15,
            }

            posicion_foto = posiciones_fotos.get(
                nombre.strip().lower(),
                35
            )

            estilo_foto = (
                "background-image: "
                "linear-gradient(90deg, #1B1C22 0%, "
                "rgba(27,28,34,0.85) 35%, "
                "rgba(27,28,34,0.15) 100%), "
                f"url('{foto_jugador}'); "
                "background-size: cover; "
                "background-position: center 35%;"
                if foto_jugador
                else ""
            )


            ruta_escudo = Path("assets/escudo_chamar.png")
            escudo_banner = ""
            if ruta_escudo.exists():
                import base64
                escudo_banner = (
                    "data:image/png;base64,"
                    + base64.b64encode(ruta_escudo.read_bytes()).decode()
                )

            with conectar() as conexion_banner:
                partidos_registrados_banner = conexion_banner.execute(
                    """
                    SELECT COUNT(*)
                    FROM partidos
                    WHERE temporada_id = ?
                    """,
                    (opciones[seleccion],)
                ).fetchone()[0]

            perfil = f"""
<div class="chv-profile-banner" style="
    display:grid;
    grid-template-columns:43% 25% 32%;
    height:280px;
    width:100%;
    overflow:hidden;
    border-radius:14px;
    border:1px solid #363842;
    border-left:5px solid #FFD700;
    background:#15171E;
    color:white;
">

    <div style="
        position:relative;
        padding:24px 28px;
        display:flex;
        flex-direction:column;
        justify-content:center;
        overflow:hidden;
        background:repeating-linear-gradient(135deg,transparent 0px,transparent 31px,rgba(255,215,0,0.035) 32px,transparent 33px,transparent 65px),radial-gradient(ellipse at 75% 20%,rgba(180,145,50,0.10),transparent 60%),linear-gradient(110deg,#14161D,#20242E);
    ">

        <div style="
            position:absolute;
            right:8px;
            top:0;
            font-size:155px;
            font-weight:900;
            color:transparent;
            -webkit-text-stroke:2px rgba(190,166,79,0.22);
            line-height:1;
            pointer-events:none;
        ">#{dorsal_seguro}</div>

        <div style="
            position:relative;
            color:#FFD700;
            font-size:10px;
            letter-spacing:2px;
            font-weight:800;
            margin-bottom:13px;
        ">
            CHAMARTÍN VERGARA · PERFIL DE JUGADOR
        </div>

        <div style="
            position:relative;
            font-size:clamp(24px,2.6vw,39px);
            font-weight:900;
            line-height:1.05;
            text-transform:uppercase;
            max-width:100%;
            overflow-wrap:anywhere;
        ">
            {nombre_seguro.upper()}
        </div>

        <div style="
            position:relative;
            display:flex;
            gap:10px;
            margin-top:17px;
            font-size:12px;
            font-weight:800;
        ">
            <span style="
                padding:8px 13px;
                border-radius:7px;
                background:#30333D;
                border:1px solid #444752;
            "># {dorsal_seguro}</span>

            <span style="
                padding:8px 13px;
                border-radius:7px;
                background:#30333D;
                border:1px solid #444752;
            ">{posicion_segura.upper()}</span>
        </div>

    </div>

    <div style="
        position:relative;
        height:280px;
        overflow:hidden;
        border-left:5px solid #FFD700;
        border-right:5px solid #FFD700;
        transform:skewX(-9deg);
        background:#252730;
    ">
        <div style="
            position:absolute;
            inset:-18px;
            transform:skewX(9deg);
            background-image:url('{foto_jugador}');
            background-size:cover;
            background-position:center {posicion_foto}%;
            background-repeat:no-repeat;
        "></div>
    </div>

            <div class="chv-banner-details" style="background-image:repeating-linear-gradient(135deg,transparent 0px,transparent 30px,rgba(255,215,0,0.025) 31px,transparent 32px,transparent 62px),linear-gradient(145deg,#171c26,#10141d);
    padding:14px 18px;
    display:grid;
    grid-template-columns:1.35fr 1fr;
    align-items:center;
    gap:14px;
    background:
        repeating-linear-gradient(
            135deg,
            transparent 0px,
            transparent 17px,
            rgba(255,215,0,0.035) 18px,
            transparent 19px
        ),
        linear-gradient(100deg,#191C24,#11151D);
    color:white;
    font-size:12px;
">
    <div style="display:flex;flex-direction:column;min-width:0;">

        <div style="display:flex;align-items:center;gap:12px;padding:8px 0;border-bottom:1px solid #30343C;">
            <span class="chv-banner-icon" style="display:inline-flex;width:28px;height:28px;min-width:28px;color:#969BA7;align-items:center;justify-content:center;margin-right:12px;"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor"
stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
<circle cx="12" cy="7" r="3.5"/>
<path d="M5 21v-3a7 7 0 0 1 14 0v3H5z"/>
</svg></span>
            <div>
                <div style="color:#969BA7;white-space:nowrap;">POSICIÓN</div>
                <strong style="font-size:15px;">{posicion_segura}</strong>
            </div>
        </div>

        <div style="display:flex;align-items:center;gap:12px;padding:8px 0;border-bottom:1px solid #30343C;">
            <span class="chv-banner-icon" style="display:inline-flex;width:28px;height:28px;min-width:28px;color:#969BA7;align-items:center;justify-content:center;margin-right:12px;"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor"
stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
<rect x="3" y="5" width="18" height="16" rx="1"/>
<path d="M7 3v4M17 3v4M3 10h18"/>
<path d="M7 14h2M12 14h2M17 14h1M7 18h2M12 18h2"/>
</svg></span>
            <div>
                <div style="color:#969BA7;white-space:nowrap;">TEMPORADA</div>
                <strong style="font-size:15px;">2026/2027</strong>
            </div>
        </div>

        <div style="display:flex;align-items:center;gap:12px;padding:8px 0;border-bottom:1px solid #30343C;">
            <span class="chv-banner-icon" style="display:inline-flex;width:28px;height:28px;min-width:28px;color:#969BA7;align-items:center;justify-content:center;margin-right:12px;"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor"
stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
<circle cx="12" cy="7" r="3"/>
<circle cx="4.5" cy="10" r="2"/>
<circle cx="19.5" cy="10" r="2"/>
<path d="M6 21v-3a6 6 0 0 1 12 0v3H6z"/>
<path d="M2 20v-3a4 4 0 0 1 3-3.8M22 20v-3a4 4 0 0 0-3-3.8"/>
</svg></span>
            <div>
                <div style="color:#969BA7;white-space:nowrap;">EQUIPO</div>
                <strong style="font-size:15px;white-space:nowrap;">Chamartín Vergara</strong>
            </div>
        </div>

        <div style="display:flex;align-items:center;gap:12px;padding:8px 0;">
            <span class="chv-banner-icon" style="display:inline-flex;width:28px;height:28px;min-width:28px;color:#969BA7;align-items:center;justify-content:center;margin-right:12px;"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor"
stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
<path d="M3 21h18"/>
<rect x="5" y="13" width="3" height="8"/>
<rect x="11" y="8" width="3" height="13"/>
<rect x="17" y="3" width="3" height="18"/>
</svg></span>
            <div>
                <div style="color:#969BA7;white-space:nowrap;">PARTIDOS REGISTRADOS</div>
                <strong style="font-size:15px;">{partidos_registrados_banner}</strong>
            </div>
        </div>

    </div>

    <div style="display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;min-width:0;width:100%;text-align:center;">
        <img src="{escudo_banner}" style="width:140px;max-width:100%;height:160px;object-fit:contain;transform:translateY(-12px);">
        <div style="font-size:17px;font-weight:900;color:#969BA7;letter-spacing:1px;">CHV1995</div>
        <div style="width:75px;height:4px;background:#FFD700;border-radius:4px;"></div>
    </div>
</div>

</div>
"""

            perfil = "\n".join(
                linea.strip()
                for linea in perfil.splitlines()
                if linea.strip()
            )
            st.markdown(perfil, unsafe_allow_html=True)

            
            import plotly.graph_objects as go

            temporada_perfil_id = opciones[seleccion]

            with conectar() as conexion:
                jugador_perfil = conexion.execute("""
                    SELECT id
                    FROM jugadores
                    WHERE temporada_id = ?
                      AND dorsal = ?
            """, (
                temporada_perfil_id,
                dorsal
            )).fetchone()

                if jugador_perfil:
                    jugador_perfil_id = jugador_perfil[0]

                    registros = conexion.execute("""
                        SELECT
                            ef.fundamento,
                            SUM(ef.total_acciones),
                            SUM(ef.puntos),
                            SUM(ef.errores),
                            SUM(ef.bloqueos_recibidos),
                            SUM(CASE WHEN ef.total_acciones > 0 AND ef.porcentaje_positivo IS NOT NULL THEN ef.total_acciones * ef.porcentaje_positivo END),
                            SUM(CASE WHEN ef.total_acciones > 0 AND ef.porcentaje_positivo IS NOT NULL THEN ef.total_acciones END)
                        FROM estadisticas_fundamento ef
                        JOIN partidos p ON p.id = ef.partido_id
                        WHERE ef.jugador_id = ?
                          AND p.temporada_id = ?
                        GROUP BY ef.fundamento
                    """, (
                        jugador_perfil_id,
                        temporada_perfil_id
                    )).fetchall()

                    referencias = conexion.execute("""
                        SELECT
                            ef.fundamento,
                            ef.jugador_id,
                            SUM(ef.total_acciones),
                            SUM(ef.puntos)
                        FROM estadisticas_fundamento ef
                        JOIN partidos p ON p.id = ef.partido_id
                        WHERE p.temporada_id = ?
                        GROUP BY ef.fundamento, ef.jugador_id
                    """, (temporada_perfil_id,)).fetchall()

                    partidos = conexion.execute("""
                        SELECT COUNT(DISTINCT ef.partido_id)
                        FROM estadisticas_fundamento ef
                        JOIN partidos p ON p.id = ef.partido_id
                        WHERE ef.jugador_id = ?
                          AND p.temporada_id = ?
                    """, (
                        jugador_perfil_id,
                        temporada_perfil_id
                    )).fetchone()[0]
                else:
                    registros = []
                    referencias = []
                    partidos = 0

            if not registros:
                st.info(
                    "Todavía no hay estadísticas registradas "
                    "para este jugador."
                )
            resumen = {
                fila[0]: {
                    "acciones": fila[1],
                    "puntos": fila[2],
                    "errores": fila[3],
                    "bloqueos_recibidos": fila[4],
                    "porcentaje_positivo": (
                        fila[5] / fila[6]
                        if fila[5] is not None and fila[6]
                        else None
                    ),
                    "porcentaje_puntos": (
                        fila[2] / fila[1] * 100
                        if fila[1] and fila[2] is not None
                        else None
                    )
                }
                for fila in registros
            }

            puntos_ataque = resumen.get("Ataque", {}).get("puntos") or 0
            puntos_saque = resumen.get("Saque", {}).get("puntos") or 0
            puntos_bloqueo = resumen.get("Bloqueo", {}).get("puntos") or 0

            if str(posicion).strip().lower() == "colocador":
                tab_direccion, tab_detalladas, tab_historial = st.tabs([
                    "🎯 Dirección de juego",
                    "📊 Estadísticas detalladas",
                    "📅 Historial de partidos",
                ])

                with tab_direccion:
                    from perfil_colocador import mostrar_perfil_colocador
                    mostrar_perfil_colocador(partidos, resumen, jugador_perfil_id, temporada_perfil_id)

                with tab_detalladas:
                    # ESTADÍSTICAS DETALLADAS DEL JUGADOR
                    with conectar() as conexion:
                        conexion.row_factory = sqlite3.Row

                        filas_detalladas = conexion.execute(
                            '''
                            SELECT
                                ef.fundamento,
                                SUM(ef.total_acciones) AS acciones,
                                SUM(ef.errores) AS errores,
                                SUM(ef.puntos) AS puntos,
                                SUM(ef.bloqueos_recibidos) AS bloqueos_recibidos,

                                SUM(
                                    CASE
                                        WHEN ef.total_acciones > 0
                                        AND ef.eficiencia_original IS NOT NULL
                                        THEN ef.total_acciones * ef.eficiencia_original
                                    END
                                ) /
                                NULLIF(
                                    SUM(
                                        CASE
                                            WHEN ef.total_acciones > 0
                                            AND ef.eficiencia_original IS NOT NULL
                                            THEN ef.total_acciones
                                        END
                                    ), 0
                                ) AS eficiencia_original,

                                SUM(
                                    CASE
                                        WHEN ef.total_acciones > 0
                                        AND ef.porcentaje_positivo IS NOT NULL
                                        THEN ef.total_acciones * ef.porcentaje_positivo
                                    END
                                ) /
                                NULLIF(
                                    SUM(
                                        CASE
                                            WHEN ef.total_acciones > 0
                                            AND ef.porcentaje_positivo IS NOT NULL
                                            THEN ef.total_acciones
                                        END
                                    ), 0
                                ) AS porcentaje_positivo,

                                SUM(
                                    CASE
                                        WHEN ef.total_acciones > 0
                                        AND ef.porcentaje_excelente IS NOT NULL
                                        THEN ef.total_acciones * ef.porcentaje_excelente
                                    END
                                ) /
                                NULLIF(
                                    SUM(
                                        CASE
                                            WHEN ef.total_acciones > 0
                                            AND ef.porcentaje_excelente IS NOT NULL
                                            THEN ef.total_acciones
                                        END
                                    ), 0
                                ) AS porcentaje_excelente

                            FROM estadisticas_fundamento ef

                            JOIN partidos p
                                ON p.id = ef.partido_id

                            WHERE ef.jugador_id = ?
                              AND p.temporada_id = ?

                            GROUP BY ef.fundamento
                            ''',
                            (
                                jugador_perfil_id,
                                temporada_perfil_id
                            )
                        ).fetchall()

                    mostrar_estadisticas_detalladas(
                        [dict(fila) for fila in filas_detalladas]
                    )


                with tab_historial:
                    # HISTORIAL INDIVIDUAL DE PARTIDOS
                    st.markdown("---")
                    st.markdown("### 📅 Historial de partidos")

                    with conectar() as conexion:
                        partidos_jugador = conexion.execute("""
                            SELECT
                                p.id,
                                p.jornada,
                                p.rival,
                                p.fecha,
                                p.resultado
                            FROM partidos p
                            WHERE p.temporada_id = ?
                              AND EXISTS (
                                  SELECT 1
                                  FROM estadisticas_fundamento ef
                                  WHERE ef.partido_id = p.id
                                    AND ef.jugador_id = ?
                              )
                            ORDER BY p.fecha DESC, p.jornada DESC
                        """, (
                            temporada_perfil_id,
                            jugador_perfil_id
                        )).fetchall()

                    if partidos_jugador:
                        opciones_partidos = {
                            f"Jornada {jornada} · {rival} · {fecha} · {resultado}": partido_id
                            for partido_id, jornada, rival, fecha, resultado
                            in partidos_jugador
                        }


                        with conectar() as conexion:
                            historial = conexion.execute(
                                '''
                                SELECT
                                    p.jornada,
                                    p.rival,
                                    p.fecha,
                                    p.resultado,
                                    COALESCE(SUM(
                                        CASE WHEN ef.fundamento IN ('Ataque', 'Saque', 'Bloqueo')
                                        THEN ef.puntos ELSE 0 END
                                    ), 0),
                                    COALESCE(SUM(
                                        CASE WHEN ef.fundamento = 'Ataque'
                                        THEN ef.puntos ELSE 0 END
                                    ), 0),
                                    COALESCE(SUM(
                                        CASE WHEN ef.fundamento = 'Saque'
                                        THEN ef.puntos ELSE 0 END
                                    ), 0),
                                    COALESCE(SUM(
                                        CASE WHEN ef.fundamento = 'Bloqueo'
                                        THEN ef.puntos ELSE 0 END
                                    ), 0)
                                FROM partidos p
                                JOIN estadisticas_fundamento ef
                                    ON ef.partido_id = p.id
                                WHERE ef.jugador_id = ?
                                GROUP BY p.id
                                ORDER BY p.fecha DESC, p.jornada DESC
                                ''',
                                (jugador_perfil_id,)
                            ).fetchall()

                        filas_historial = []

                        for registro in historial:
                            jornada, rival, fecha, resultado, total, ataque, saque, bloqueo = registro

                            try:
                                fecha_visible = __import__('datetime').datetime.strptime(
                                    fecha, "%Y-%m-%d"
                                ).strftime("%d/%m/%Y")
                            except (ValueError, TypeError):
                                fecha_visible = fecha or "—"

                            filas_historial.append({
                                "Jornada": jornada,
                                "Rival": rival,
                                "Fecha": fecha_visible,
                                "Resultado": resultado,
                                "Ataque": ataque,
                                "Saque": saque,
                                "Bloqueo": bloqueo,
                                "Puntos": total,
                            })

                        if str(posicion).strip().lower() == "colocador":
                            from historial_colocadores import mostrar_historial_colocadores
                            mostrar_historial_colocadores(jugador_perfil_id)
                            with st.expander("🏐 Ver también estadísticas ofensivas"):
                                mostrar_tabla_html(
                            filas_historial,
                            ayudas={
                                "Jornada": "Número de jornada de la competición.",
                                "Rival": "Equipo contra el que se disputó el partido.",
                                "Fecha": "Fecha en la que se disputó el encuentro.",
                                "Resultado": "Marcador final del partido expresado en sets.",
                                "Ataque": "Puntos directos conseguidos mediante ataques.",
                                "Saque": "Puntos directos conseguidos mediante el servicio.",
                                "Bloqueo": "Puntos directos conseguidos mediante bloqueos.",
                                "Puntos": "Total de puntos: ataque + saque + bloqueo.",
                            },
                        )

                                st.markdown("#### 🔎 Desglose individual del partido")

                                partido_seleccionado = st.selectbox(
                                    "Selecciona un partido",
                                    list(opciones_partidos),
                                    key=f"historial_colocador_a_{jugador_perfil_id}"
                                )
                        else:
                            mostrar_tabla_html(
                        filas_historial,
                        ayudas={
                            "Jornada": "Número de jornada de la competición.",
                            "Rival": "Equipo contra el que se disputó el partido.",
                            "Fecha": "Fecha en la que se disputó el encuentro.",
                            "Resultado": "Marcador final del partido expresado en sets.",
                            "Ataque": "Puntos directos conseguidos mediante ataques.",
                            "Saque": "Puntos directos conseguidos mediante el servicio.",
                            "Bloqueo": "Puntos directos conseguidos mediante bloqueos.",
                            "Puntos": "Total de puntos: ataque + saque + bloqueo.",
                        },
                    )

                            st.markdown("#### 🔎 Desglose individual del partido")

                            partido_seleccionado = st.selectbox(
                                "Selecciona un partido",
                                list(opciones_partidos),
                                key=f"historial_colocador_b_{jugador_perfil_id}"
                            )

                        partido_id = opciones_partidos[partido_seleccionado]

                        with conectar() as conexion:
                            estadisticas_partido = conexion.execute("""
                                SELECT
                                    fundamento,
                                    total_acciones,
                                    errores,
                                    puntos,
                                    bloqueos_recibidos,
                                    porcentaje_puntos,
                                    eficiencia_original,
                                    porcentaje_excelente,
                                    porcentaje_positivo
                                FROM estadisticas_fundamento
                                WHERE partido_id = ?
                                  AND jugador_id = ?
                                ORDER BY CASE fundamento
                                    WHEN 'Ataque' THEN 1
                                    WHEN 'Saque' THEN 2
                                    WHEN 'Recepción' THEN 3
                                    WHEN 'Defensa' THEN 4
                                    WHEN 'Bloqueo' THEN 5
                                    ELSE 6
                                END
                            """, (
                                partido_id,
                                jugador_perfil_id
                            )).fetchall()

                        def valor_perfil(valor, porcentaje=False):
                            if valor is None:
                                return "—"
                            if porcentaje:
                                return f"{valor:g} %"
                            return str(valor)

                        filas = []

                        for fila in estadisticas_partido:
                            filas.append({
                                "Fundamento": fila[0],
                                "Acciones": valor_perfil(fila[1]),
                                "Errores": valor_perfil(fila[2]),
                                "Puntos": valor_perfil(fila[3]),
                                "Bloqueos recibidos": valor_perfil(fila[4]),
                                "% puntos": valor_perfil(fila[5], True),
                                "Eficiencia PDF": valor_perfil(fila[6], True),
                                "% excelente": valor_perfil(fila[7], True),
                                "% positivo": valor_perfil(fila[8], True),
                            })

                        import pandas as pd

                        tabla_centrada = pd.DataFrame(filas).style.set_properties(
                            **{"text-align": "center"}
                        ).set_table_styles([
                            {"selector": "th", "props": [("text-align", "center")]}
                        ])

                        mostrar_tabla_html(filas)

                        st.caption(
                            "— significa dato no registrado o no aplicable. "
                            "Los porcentajes del PDF se conservan sin recalcular."
                        )
                    else:
                        st.info(
                            "Todavía no hay partidos con estadísticas "
                            "individuales para este jugador."
                        )


            # CHV_PERFIL_LIBERO_V1
            elif str(posicion).strip().lower() in ('líbero', 'libero'):
                from perfil_libero import mostrar_perfil_libero
                mostrar_perfil_libero(
                    jugador_perfil_id,
                    temporada_perfil_id
                )
            else:
                mostrar_panel_rendimiento(partidos, resumen)
                # ESTADÍSTICAS DETALLADAS DEL JUGADOR
                with conectar() as conexion:
                    conexion.row_factory = sqlite3.Row

                    filas_detalladas = conexion.execute(
                        '''
                        SELECT
                            ef.fundamento,
                            SUM(ef.total_acciones) AS acciones,
                            SUM(ef.errores) AS errores,
                            SUM(ef.puntos) AS puntos,
                            SUM(ef.bloqueos_recibidos) AS bloqueos_recibidos,

                            SUM(
                                CASE
                                    WHEN ef.total_acciones > 0
                                    AND ef.eficiencia_original IS NOT NULL
                                    THEN ef.total_acciones * ef.eficiencia_original
                                END
                            ) /
                            NULLIF(
                                SUM(
                                    CASE
                                        WHEN ef.total_acciones > 0
                                        AND ef.eficiencia_original IS NOT NULL
                                        THEN ef.total_acciones
                                    END
                                ), 0
                            ) AS eficiencia_original,

                            SUM(
                                CASE
                                    WHEN ef.total_acciones > 0
                                    AND ef.porcentaje_positivo IS NOT NULL
                                    THEN ef.total_acciones * ef.porcentaje_positivo
                                END
                            ) /
                            NULLIF(
                                SUM(
                                    CASE
                                        WHEN ef.total_acciones > 0
                                        AND ef.porcentaje_positivo IS NOT NULL
                                        THEN ef.total_acciones
                                    END
                                ), 0
                            ) AS porcentaje_positivo,

                            SUM(
                                CASE
                                    WHEN ef.total_acciones > 0
                                    AND ef.porcentaje_excelente IS NOT NULL
                                    THEN ef.total_acciones * ef.porcentaje_excelente
                                END
                            ) /
                            NULLIF(
                                SUM(
                                    CASE
                                        WHEN ef.total_acciones > 0
                                        AND ef.porcentaje_excelente IS NOT NULL
                                        THEN ef.total_acciones
                                    END
                                ), 0
                            ) AS porcentaje_excelente

                        FROM estadisticas_fundamento ef

                        JOIN partidos p
                            ON p.id = ef.partido_id

                        WHERE ef.jugador_id = ?
                          AND p.temporada_id = ?

                        GROUP BY ef.fundamento
                        ''',
                        (
                            jugador_perfil_id,
                            temporada_perfil_id
                        )
                    ).fetchall()

                mostrar_estadisticas_detalladas(
                    [dict(fila) for fila in filas_detalladas]
                )

                # HISTORIAL INDIVIDUAL DE PARTIDOS
                st.markdown("---")
                st.markdown("### 📅 Historial de partidos")

                with conectar() as conexion:
                    partidos_jugador = conexion.execute("""
                        SELECT
                            p.id,
                            p.jornada,
                            p.rival,
                            p.fecha,
                            p.resultado
                        FROM partidos p
                        WHERE p.temporada_id = ?
                          AND EXISTS (
                              SELECT 1
                              FROM estadisticas_fundamento ef
                              WHERE ef.partido_id = p.id
                                AND ef.jugador_id = ?
                          )
                        ORDER BY p.fecha DESC, p.jornada DESC
                    """, (
                        temporada_perfil_id,
                        jugador_perfil_id
                    )).fetchall()

                if partidos_jugador:
                    opciones_partidos = {
                        f"Jornada {jornada} · {rival} · {fecha} · {resultado}": partido_id
                        for partido_id, jornada, rival, fecha, resultado
                        in partidos_jugador
                    }


                    with conectar() as conexion:
                        historial = conexion.execute(
                            '''
                            SELECT
                                p.jornada,
                                p.rival,
                                p.fecha,
                                p.resultado,
                                COALESCE(SUM(
                                    CASE WHEN ef.fundamento IN ('Ataque', 'Saque', 'Bloqueo')
                                    THEN ef.puntos ELSE 0 END
                                ), 0),
                                COALESCE(SUM(
                                    CASE WHEN ef.fundamento = 'Ataque'
                                    THEN ef.puntos ELSE 0 END
                                ), 0),
                                COALESCE(SUM(
                                    CASE WHEN ef.fundamento = 'Saque'
                                    THEN ef.puntos ELSE 0 END
                                ), 0),
                                COALESCE(SUM(
                                    CASE WHEN ef.fundamento = 'Bloqueo'
                                    THEN ef.puntos ELSE 0 END
                                ), 0)
                            FROM partidos p
                            JOIN estadisticas_fundamento ef
                                ON ef.partido_id = p.id
                            WHERE ef.jugador_id = ?
                            GROUP BY p.id
                            ORDER BY p.fecha DESC, p.jornada DESC
                            ''',
                            (jugador_perfil_id,)
                        ).fetchall()

                    filas_historial = []

                    for registro in historial:
                        jornada, rival, fecha, resultado, total, ataque, saque, bloqueo = registro

                        try:
                            fecha_visible = __import__('datetime').datetime.strptime(
                                fecha, "%Y-%m-%d"
                            ).strftime("%d/%m/%Y")
                        except (ValueError, TypeError):
                            fecha_visible = fecha or "—"

                        filas_historial.append({
                            "Jornada": jornada,
                            "Rival": rival,
                            "Fecha": fecha_visible,
                            "Resultado": resultado,
                            "Ataque": ataque,
                            "Saque": saque,
                            "Bloqueo": bloqueo,
                            "Puntos": total,
                        })

                    if str(posicion).strip().lower() == "colocador":
                        from historial_colocadores import mostrar_historial_colocadores
                        mostrar_historial_colocadores(jugador_perfil_id)
                        with st.expander("🏐 Ver también estadísticas ofensivas"):
                            mostrar_tabla_html(
                        filas_historial,
                        ayudas={
                            "Jornada": "Número de jornada de la competición.",
                            "Rival": "Equipo contra el que se disputó el partido.",
                            "Fecha": "Fecha en la que se disputó el encuentro.",
                            "Resultado": "Marcador final del partido expresado en sets.",
                            "Ataque": "Puntos directos conseguidos mediante ataques.",
                            "Saque": "Puntos directos conseguidos mediante el servicio.",
                            "Bloqueo": "Puntos directos conseguidos mediante bloqueos.",
                            "Puntos": "Total de puntos: ataque + saque + bloqueo.",
                        },
                    )

                            st.markdown("#### 🔎 Desglose individual del partido")

                            partido_seleccionado = st.selectbox(
                                "Selecciona un partido",
                                list(opciones_partidos),
                                key=f"historial_general_a_{jugador_perfil_id}"
                            )
                    else:
                        mostrar_tabla_html(
                    filas_historial,
                    ayudas={
                        "Jornada": "Número de jornada de la competición.",
                        "Rival": "Equipo contra el que se disputó el partido.",
                        "Fecha": "Fecha en la que se disputó el encuentro.",
                        "Resultado": "Marcador final del partido expresado en sets.",
                        "Ataque": "Puntos directos conseguidos mediante ataques.",
                        "Saque": "Puntos directos conseguidos mediante el servicio.",
                        "Bloqueo": "Puntos directos conseguidos mediante bloqueos.",
                        "Puntos": "Total de puntos: ataque + saque + bloqueo.",
                    },
                )

                        st.markdown("#### 🔎 Desglose individual del partido")

                        partido_seleccionado = st.selectbox(
                            "Selecciona un partido",
                            list(opciones_partidos),
                            key=f"historial_general_b_{jugador_perfil_id}"
                        )

                    partido_id = opciones_partidos[partido_seleccionado]

                    with conectar() as conexion:
                        estadisticas_partido = conexion.execute("""
                            SELECT
                                fundamento,
                                total_acciones,
                                errores,
                                puntos,
                                bloqueos_recibidos,
                                porcentaje_puntos,
                                eficiencia_original,
                                porcentaje_excelente,
                                porcentaje_positivo
                            FROM estadisticas_fundamento
                            WHERE partido_id = ?
                              AND jugador_id = ?
                            ORDER BY CASE fundamento
                                WHEN 'Ataque' THEN 1
                                WHEN 'Saque' THEN 2
                                WHEN 'Recepción' THEN 3
                                WHEN 'Defensa' THEN 4
                                WHEN 'Bloqueo' THEN 5
                                ELSE 6
                            END
                        """, (
                            partido_id,
                            jugador_perfil_id
                        )).fetchall()

                    def valor_perfil(valor, porcentaje=False):
                        if valor is None:
                            return "—"
                        if porcentaje:
                            return f"{valor:g} %"
                        return str(valor)

                    filas = []

                    for fila in estadisticas_partido:
                        filas.append({
                            "Fundamento": fila[0],
                            "Acciones": valor_perfil(fila[1]),
                            "Errores": valor_perfil(fila[2]),
                            "Puntos": valor_perfil(fila[3]),
                            "Bloqueos recibidos": valor_perfil(fila[4]),
                            "% puntos": valor_perfil(fila[5], True),
                            "Eficiencia PDF": valor_perfil(fila[6], True),
                            "% excelente": valor_perfil(fila[7], True),
                            "% positivo": valor_perfil(fila[8], True),
                        })

                    import pandas as pd

                    tabla_centrada = pd.DataFrame(filas).style.set_properties(
                        **{"text-align": "center"}
                    ).set_table_styles([
                        {"selector": "th", "props": [("text-align", "center")]}
                    ])

                    mostrar_tabla_html(filas)

                    st.caption(
                        "— significa dato no registrado o no aplicable. "
                        "Los porcentajes del PDF se conservan sin recalcular."
                    )
                else:
                    st.info(
                        "Todavía no hay partidos con estadísticas "
                        "individuales para este jugador."
                    )

elif menu == "Partidos":
    st.header("Gestión de partidos")
    with conectar() as conexion:
        temporadas = conexion.execute("""
            SELECT temporadas.id, equipos.nombre, temporadas.nombre
            FROM temporadas
            JOIN equipos ON temporadas.equipo_id = equipos.id
            ORDER BY equipos.nombre, temporadas.nombre
        """).fetchall()

    if temporadas:
        opciones = {
            f"{equipo} - {temporada}": temporada_id
            for temporada_id, equipo, temporada in temporadas
        }

        seleccion = st.selectbox(
            "Equipo y temporada",
            list(opciones.keys())
        )

        if st.session_state["admin_autenticado"]:
            with st.expander("➕ Registrar nuevo partido"):
                jornada = st.number_input(
                    "Número de jornada",
                    min_value=1,
                    step=1
                )

                rival = st.text_input("Nombre del rival")
                fecha = st.date_input("Fecha del partido")

                resultado = st.text_input(
                    "Resultado",
                    placeholder="Ejemplo: 3-1"
                )

                if st.button("Registrar partido"):
                    if rival.strip() and resultado.strip():
                        with conectar() as conexion:
                            conexion.execute("""
                                INSERT INTO partidos
                                (temporada_id, jornada, rival, fecha, resultado)
                                VALUES (?, ?, ?, ?, ?)
                            """, (
                                opciones[seleccion],
                                jornada,
                                rival.strip(),
                                fecha.isoformat(),
                                resultado.strip()
                            ))

                        st.success("Partido registrado correctamente.")
                    else:
                        st.warning("Introduce el rival y el resultado.")

        # CHV_MATCH_CENTER_V2
        import base64 as _mc_b64
        import html as _mc_html
        import unicodedata as _mc_unicode
        from pathlib import Path as _mc_Path
        from datetime import datetime as _mc_datetime

        def _mc_normalizar(texto):
            texto = _mc_unicode.normalize("NFKD", str(texto))
            return "".join(c.lower() for c in texto if c.isascii() and c.isalnum())

        def _mc_logo(nombre):
            clave = _mc_normalizar(nombre)
            candidatos = []

            for imagen in _mc_Path("assets/rivales").glob("*"):
                if imagen.suffix.lower() not in (".png", ".jpg", ".jpeg", ".webp"):
                    continue

                nombre_archivo = _mc_normalizar(imagen.stem)

                if nombre_archivo and (nombre_archivo in clave or clave in nombre_archivo):
                    candidatos.append((len(nombre_archivo), imagen))

            if not candidatos:
                return '<span style="font-size:30px;color:#777;">◇</span>'

            imagen = max(candidatos, key=lambda x: x[0])[1]
            mime = {".png":"png", ".webp":"webp"}.get(imagen.suffix.lower(), "jpeg")
            datos = _mc_b64.b64encode(imagen.read_bytes()).decode()

            return f'<img src="data:image/{mime};base64,{datos}" class="mc-logo">'

        st.html('<style>\n        .mc-header {\n            background:\n                repeating-linear-gradient(135deg,transparent 0px,transparent 70px,#ffffff03 71px,transparent 72px),\n                radial-gradient(ellipse at top left,#ffd70020,transparent 65%),\n                linear-gradient(110deg,#22232a,#15171e);\n            border:1px solid #353842;\n            border-left:4px solid #ffd700;\n            border-radius:18px;\n            padding:32px;\n            margin:10px 0 20px;\n        }\n        .mc-card {\n            display:grid;\n            grid-template-columns:0.65fr 2.4fr 1fr 1fr 1.1fr;\n            align-items:center;\n            gap:16px;\n            padding:16px 22px;\n            min-height:100px;\n            background:\n                repeating-linear-gradient(135deg,transparent 0px,transparent 70px,#ffffff02 71px,transparent 72px),\n                linear-gradient(110deg,#22242c,#171920);\n            border:1px solid #353842;\n            border-left:3px solid #ffd700;\n            border-radius:14px;\n            margin-bottom:5px;\n        }\n        .mc-card small {\n            display:block;\n            color:#969aa7;\n            font-size:10px;\n            font-weight:800;\n            letter-spacing:1.5px;\n            margin-bottom:6px;\n        }\n        .mc-card strong {\n            color:white;\n            font-size:16px;\n            font-weight:800;\n        }\n        .mc-round,.mc-score,.mc-date,.mc-status {\n            text-align:center;\n        }\n        .mc-round strong {\n            color:#ffd700;\n            font-size:28px;\n        }\n        .mc-score strong {\n            font-size:34px;\n            font-weight:900;\n        }\n        .mc-opponent {\n            display:flex;\n            align-items:center;\n            gap:16px;\n            min-width:0;\n        }\n        .mc-logo {\n            width:58px;\n            height:58px;\n            object-fit:contain;\n            flex-shrink:0;\n        }\n        .mc-status span {\n            display:inline-block;\n            padding:8px 14px;\n            border-radius:20px;\n            font-size:10px;\n            font-weight:800;\n            letter-spacing:1px;\n        }\n        @media(max-width:768px) {\n            .mc-card {\n                grid-template-columns:0.7fr 2fr 1fr;\n                padding:14px;\n                gap:10px;\n            }\n            .mc-date {\n                grid-column:2;\n            }\n            .mc-logo {\n                width:38px;\n                height:38px;\n            }\n            .mc-score strong {\n                font-size:25px;\n            }\n            .mc-card strong {\n                overflow-wrap:anywhere;\n            }\n        }\n        </style>')
        st.html("""
        <div style="
            background:
                repeating-linear-gradient(
                    135deg,
                    transparent 0px,
                    transparent 65px,
                    rgba(255,215,0,0.025) 66px,
                    transparent 67px
                ),
                radial-gradient(
                    ellipse at top center,
                    #ffd70015,
                    transparent 70%
                ),
                linear-gradient(110deg,#202127,#15171e);
            border:1px solid #353842;
            border-left:3px solid #ffd700;
            border-radius:16px;
            padding:17px 20px;
            text-align:center;
            box-sizing:border-box;
        ">
            <div style="
                color:#ffd700;
                font-size:10px;
                font-weight:800;
                letter-spacing:3.5px;
                margin-bottom:5px;
            ">
                CHAMARTÍN VERGARA · COMPETICIÓN
            </div>

            <div style="
                color:#ffffff;
                font-size:clamp(25px,3vw,34px);
                font-weight:900;
                line-height:1.15;
                margin:0;
            ">
                MATCH CENTER
            </div>

            <div style="
                width:38px;
                height:2px;
                background:#ffd700;
                margin:8px auto;
                border-radius:2px;
            "></div>

            <div style="
                color:#a0a4af;
                font-size:12px;
                line-height:1.2;
            ">
                Resultados de la temporada
            </div>
        </div>
        """)

        with conectar() as conexion:
            partidos = conexion.execute("""
                SELECT id, jornada, rival, fecha, resultado
                FROM partidos
                WHERE temporada_id = ?
                ORDER BY jornada ASC, fecha ASC
            """, (opciones[seleccion],)).fetchall()

        if partidos:
            for partido in partidos:
                partido_id, jornada, rival, fecha, resultado = partido

                try:
                    sets_favor, sets_contra = map(int, resultado.split("-"))

                    if sets_favor > sets_contra:
                         estado = "Victoria 🟢"
                    elif sets_favor < sets_contra:
                         estado = "Derrota 🔴"
                    else:
                        estado = "Empate"
                except ValueError:
                    estado = "Resultado no válido"

                if estado.startswith("Victoria"):
                    _mc_color = "#39d98a"
                    _mc_estado = "VICTORIA"
                elif estado.startswith("Derrota"):
                    _mc_color = "#ef7777"
                    _mc_estado = "DERROTA"
                else:
                    _mc_color = "#a0a4af"
                    _mc_estado = "SIN CLASIFICAR"

                try:
                    _mc_fecha = _mc_datetime.fromisoformat(str(fecha)).strftime("%d/%m/%Y")
                except ValueError:
                    _mc_fecha = str(fecha)

                _mc_rival = _mc_html.escape(str(rival))
                _mc_resultado = _mc_html.escape(str(resultado))
                _mc_fecha = _mc_html.escape(_mc_fecha)

                st.html(f"""
                <div class="mc-card">
                    <div class="mc-round">
                        <small>JORNADA</small>
                        <strong>{jornada}</strong>
                    </div>

                    <div class="mc-opponent">
                        {_mc_logo(rival)}
                        <div>
                            <small>RIVAL</small>
                            <strong>{_mc_rival}</strong>
                        </div>
                    </div>

                    <div class="mc-score">
                        <small>RESULTADO</small>
                        <strong>{_mc_resultado}</strong>
                    </div>

                    <div class="mc-date">
                        <small>FECHA</small>
                        <strong>{_mc_fecha}</strong>
                    </div>

                    <div class="mc-status">
                        <span style="color:{_mc_color};border:1px solid {_mc_color}55;background:{_mc_color}12;">
                            {_mc_estado}
                        </span>
                    </div>
                </div>
                """)
                if st.session_state["admin_autenticado"] and st.button("🗑️Eliminar partido", key=f"eliminar_{partido_id}"): 
                    st.session_state[f"confirmar_{partido_id}"] = True
                    st.success("PRUEBA: El botón ha sido pulsado correctamente")

                if st.session_state.get(f"confirmar_{partido_id}", False):
                    st.warning(f"¿Seguro que quieres eliminar el partido contra {rival}?")

                    if st.session_state["admin_autenticado"] and st.button("Confirmar eliminación", key=f"confirmar_eliminar_{partido_id}"):   
                        with conectar() as conexion:
                            conexion.execute(
                                "DELETE FROM partidos WHERE id = ?",
                                (partido_id,)
                            )

                        st.session_state[f"confirmar_{partido_id}"] = False
                        st.rerun()

                    if st.button("Cancelar", key=f"cancelar_{partido_id}"):
                        st.session_state[f"confirmar_{partido_id}"] = False
                        st.rerun()

        else:
            st.info("Todavía no hay partidos registrados.")
    else:
        st.info("Primero debes registrar un equipo y una temporada.")

elif menu == "Estadísticas":

    # CHV_STATS_AMBIENT_V1
    st.markdown("""
<style>

[data-testid="stMainBlockContainer"],
[data-testid="stMain"] .block-container {
    padding-top: 1rem !important;
}

.chv-stats-heading {
    margin-top: -70px !important;
}

@media (max-width: 768px) {
    .chv-stats-heading {
        margin-top: 0px !important;
    }

    [data-testid="stMainBlockContainer"],
    [data-testid="stMain"] .block-container {
        padding-top: 2rem !important;
    }
}

</style>
""", unsafe_allow_html=True)
    # FIN CHV_STATS_AMBIENT_V1


    # CHV_ESTADISTICAS_CENTRADAS_V1
    st.markdown("""
    <style>
    [data-testid="stMainBlockContainer"] h1,
    [data-testid="stMainBlockContainer"] h2,
    [data-testid="stMainBlockContainer"] h3,
    [data-testid="stMainBlockContainer"] h4 {
        text-align: center !important;
    }

    [data-testid="stMainBlockContainer"] [data-testid="stCaptionContainer"] {
        text-align: center !important;
    }

    [data-testid="stMetric"] {
        text-align: center !important;
        align-items: center !important;
    }

    [data-testid="stMetricLabel"] {
        justify-content: center !important;
        width: 100%;
    }

    [data-testid="stMetricValue"] {
        text-align: center !important;
        width: 100%;
    }

    .chv-stats-table {
        width: 100%;
        overflow-x: auto;
        border-radius: 12px;
        border: 1px solid #30343e;
    }

    .chv-stats-table table {
        width: 100%;
        border-collapse: collapse;
        font-size: 14px;
    }

    .chv-stats-table th {
        text-align: center !important;
        background: #1c2029;
        color: #facc15;
        padding: 14px 10px;
        border-bottom: 2px solid #eab308;
        white-space: nowrap;
    }

    .chv-stats-table td {
        text-align: center !important;
        padding: 12px 10px;
        border-bottom: 1px solid #292d36;
        white-space: nowrap;
    }

    .chv-stats-table tr:nth-child(even) {
        background: #181b22;
    }

    .chv-stats-table tbody tr:hover {
        background: rgba(250, 204, 21, 0.07);
    }
    </style>
    """, unsafe_allow_html=True)

    def chv_tabla_centrada(datos=None, *args, **kwargs):
        import pandas as pd

        tabla = pd.DataFrame(datos).copy()
        tabla = tabla.astype(object).where(tabla.notna(), "—")

        html = tabla.to_html(
            index=False,
            escape=True,
            border=0
        )

        st.markdown(
            '<div class="chv-stats-table">' + html + '</div>',
            unsafe_allow_html=True
        )

    # FIN CHV_ESTADISTICAS_CENTRADAS_V1
    # CHV_STATS_HEADER_CINEMATIC_V1
    st.html('\n<style>\n.chv-stats-heading {\n    position: relative;\n    width: fit-content;\n    max-width: 100%;\n    margin: 0 auto;\n    box-sizing: border-box;\n    text-align: center;\n    padding: 22px clamp(16px, 4vw, 48px);\n    border: 1px solid #363b46;\n    border-radius: 16px;\n    background: linear-gradient(\n        120deg, #20232b, #14171e, #1b1e26\n    );\n}\n\n.chv-stats-heading::before,\n.chv-stats-heading::after {\n    content: "";\n    position: absolute;\n    width: 30px;\n    height: 30px;\n    pointer-events: none;\n}\n\n.chv-stats-heading::before {\n    top: -1px;\n    left: -1px;\n    border-top: 3px solid #facc15;\n    border-left: 3px solid #facc15;\n    border-top-left-radius: 16px;\n}\n\n.chv-stats-heading::after {\n    bottom: -1px;\n    right: -1px;\n    border-bottom: 3px solid #facc15;\n    border-right: 3px solid #facc15;\n    border-bottom-right-radius: 16px;\n}\n\n.chv-stats-heading .chv-eyebrow {\n    color: #facc15;\n    font-size: 11px;\n    font-weight: 800;\n    letter-spacing: 4px;\n    margin-bottom: 12px;\n}\n\n.chv-stats-heading .chv-heading-title {\n    color: #f8fafc;\n    font-size: clamp(22px, 3vw, 32px);\n    font-weight: 800;\n    letter-spacing: 1px;\n    line-height: 1.2;\n}\n\n.chv-stats-heading .chv-heading-subtitle {\n    color: #9ca3af;\n    font-size: 13px;\n    margin-top: 10px;\n}\n\n.chv-stats-heading .chv-heading-line {\n    width: 44px;\n    height: 3px;\n    background: #facc15;\n    border-radius: 3px;\n    margin: 18px auto 0;\n}\n</style>\n\n<div class="chv-stats-heading">\n    <div class="chv-eyebrow">CHV ANALYTICS</div>\n    <div class="chv-heading-title">\n        CENTRO DE RENDIMIENTO\n    </div>\n    <div class="chv-heading-subtitle">\n        Análisis de partidos · Temporada 2026/2027\n    </div>\n    <div class="chv-heading-line"></div>\n</div>\n')
    # FIN CHV_STATS_HEADER_CINEMATIC_V1

    with conectar() as conexion:
        partidos_estadisticas = conexion.execute("""
            SELECT id, jornada, rival, fecha, resultado
            FROM partidos
            ORDER BY jornada ASC, fecha ASC
        """).fetchall()

    if not partidos_estadisticas:
        st.info("Todavía no hay partidos registrados.")

    else:
        opciones = {
            f"Jornada {p[1]} · {p[2]}": p
            for p in partidos_estadisticas
        }

        partido_elegido = st.selectbox(
            "Selecciona un partido",
            list(opciones.keys())
        )

        partido = opciones[partido_elegido]
        partido_id, jornada, rival, fecha, resultado = partido

        # CHV_MATCH_CENTER_CINEMATIC_V1
        import html as _match_html
        import re as _match_re

        fecha_formateada = "/".join(str(fecha).split("-")[::-1])

        _marcador = _match_re.fullmatch(
            r"\s*(\d+)\s*[-–:]\s*(\d+)\s*",
            str(resultado)
        )

        _estado = "RESULTADO"
        _color = "#facc15"

        if _marcador:
            _local, _rival = map(int, _marcador.groups())
            if _local > _rival:
                _estado = "VICTORIA"
                _color = "#4ade80"
            elif _local < _rival:
                _estado = "DERROTA"
                _color = "#f87171"

        _rival_seguro = _match_html.escape(str(rival))
        _resultado_seguro = _match_html.escape(str(resultado))
        _jornada_segura = _match_html.escape(str(jornada))
        _fecha_segura = _match_html.escape(fecha_formateada)

        st.markdown("""
        <style>
        .chv-match-center {
            position: relative;
            overflow: hidden;
            padding: 34px 24px;
            margin: 18px 0 12px;
            border: 1px solid #343640;
            border-top: 3px solid #facc15;
            border-radius: 18px;
            background:
                radial-gradient(ellipse at 10% 50%, rgba(250,204,21,.13), transparent 45%),
                repeating-linear-gradient(135deg, transparent 0px, transparent 55px, rgba(255,255,255,.025) 56px, transparent 57px),
                linear-gradient(120deg, #202127, #11141b 55%, #1c2029);
            box-shadow: 0 16px 40px rgba(0,0,0,.3);
            text-align: center;
        }

        .chv-match-kicker {
            color: #facc15;
            font-size: 11px;
            font-weight: 800;
            letter-spacing: 3px;
        }

        .chv-match-jornada {
            color: #a4a7b2;
            font-size: 13px;
            letter-spacing: 3px;
            margin: 15px 0 24px;
        }

        .chv-match-grid {
            display: grid;
            grid-template-columns: 1fr 1.1fr 1fr;
            align-items: center;
            gap: 18px;
        }

        .chv-match-team {
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            gap: 12px;
            min-width: 0;
        }

        .chv-match-team img {
            width: 82px;
            height: 90px;
            object-fit: contain;
            filter: drop-shadow(0 0 16px rgba(250,204,21,.22));
        }

        .chv-match-name {
            color: #f5f5f5;
            font-size: clamp(15px, 2vw, 24px);
            font-weight: 850;
            text-transform: uppercase;
            overflow-wrap: anywhere;
        }

        .chv-match-rival-symbol {
            width: 82px;
            height: 90px;
            display: flex;
            align-items: center;
            justify-content: center;
            color: #9297a3;
            font-size: 48px;
        }

        .chv-match-score {
            color: #ffffff;
            font-size: clamp(44px, 7vw, 100px);
            font-weight: 900;
            line-height: 1.15;
            letter-spacing: 4px;
            font-variant-numeric: tabular-nums;
            white-space: nowrap;
        }

        .chv-match-status {
            display: inline-block;
            padding: 7px 18px;
            margin-top: 12px;
            border: 1px solid currentColor;
            border-radius: 30px;
            font-size: 11px;
            font-weight: 800;
            letter-spacing: 2px;
        }

        .chv-match-footer {
            border-top: 1px solid rgba(255,255,255,.10);
            margin-top: 30px;
            padding-top: 20px;
            display: flex;
            justify-content: center;
            gap: 35px;
            color: #a4a7b2;
            font-size: 12px;
            letter-spacing: 1.5px;
        }

        @media (max-width: 640px) {
            .chv-match-center {
                padding: 24px 10px;
            }

            .chv-match-grid {
                gap: 6px;
                grid-template-columns: 1fr 1fr 1fr;
            }

            .chv-match-team img,
            .chv-match-rival-symbol {
                width: 48px;
                height: 55px;
            }

            .chv-match-name {
                font-size: 11px;
            }

            .chv-match-score {
                font-size: clamp(26px, 7vw, 42px);
                letter-spacing: 0;
            }

            .chv-match-footer {
                gap: 15px;
                font-size: 10px;
            }

            .chv-match-status {
                padding: 5px 8px;
                font-size: 9px;
                letter-spacing: 1px;
            }
        }
        </style>
        """, unsafe_allow_html=True)


        # CHV_ESCUDOS_RIVALES_V1
        import base64 as _base64_rival
        from pathlib import Path as _PathRival

        _escudos_rivales = {
            "las rozas": "las_rozas.png",
            "arona spring in motion": "Arona.png",
            "moreno sáez sporting": "Moreno_Saez.png",
            "moreno saez sporting": "Moreno_Saez.png",
            "covadonga": "covadonga.png",
            "valladolid": "valladolid.png",
            "palencia": "palencia.png",
            "acenvolley": "acenvolley.png",
            "jatorkide": "jatorkide.png",
            "cv oleiros": "oleiros.png",
                "galdakao": "Galdakao_png.png",
            "rio duero soria": "rio_duero_soria.png",
        }

        _nombre_rival = str(rival).strip().lower()
        _archivo_rival = _escudos_rivales.get(_nombre_rival)
        _logo_rival_html = "◈"

        if _archivo_rival:
            _ruta_rival = _PathRival("assets/rivales") / _archivo_rival
            if _ruta_rival.is_file():
                _imagen_rival = _base64_rival.b64encode(
                    _ruta_rival.read_bytes()
                ).decode("ascii")
                _logo_rival_html = (
                    f'<img src="data:image/png;base64,{_imagen_rival}" '
                    'style="width:100px;height:100px;'
                    'object-fit:contain;display:block;margin:auto;'
                    'filter:drop-shadow(0 0 12px rgba(255,255,255,0.12));">'
                )
        # FIN CHV_ESCUDOS_RIVALES_V1

        st.markdown(f"""
        <div class="chv-match-center">
            <div class="chv-match-kicker">CHV ANALYTICS · MATCH CENTER</div>
            <div class="chv-match-jornada">JORNADA {_jornada_segura}</div>
            <div class="chv-match-grid">
                <div class="chv-match-team">
                    <img src="data:image/png;base64,{_chv_logo}">
                    <div class="chv-match-name">Chamartín Vergara</div>
                </div>
                <div>
                    <div class="chv-match-score">{_resultado_seguro}</div>
                    <div class="chv-match-status" style="color:{_color}">
                        {_estado}
                    </div>
                </div>
                <div class="chv-match-team">
                    <div class="chv-match-rival-symbol">{_logo_rival_html}</div>
                    <div class="chv-match-name">{_rival_seguro}</div>
                </div>
            </div>
            <div class="chv-match-footer">
                <span>FECHA · {_fecha_segura}</span>
                <span>TEMPORADA 2026/2027</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        # FIN CHV_MATCH_CENTER_CINEMATIC_V1

        with conectar() as conexion:
            colectivos = conexion.execute("""
                SELECT
                    fundamento,
                    SUM(total_acciones),
                    SUM(errores),
                    SUM(puntos)
                FROM estadisticas_fundamento
                WHERE partido_id = ?
                GROUP BY fundamento
                ORDER BY fundamento
            """, (partido_id,)).fetchall()

            individuales = conexion.execute("""
                SELECT
                    j.dorsal,
                    j.nombre,
                    j.posicion,
                    e.fundamento,
                    e.total_acciones,
                    e.errores,
                    e.puntos,
                    e.bloqueos_recibidos,
                    e.porcentaje_puntos,
                    e.eficiencia_original,
                    e.porcentaje_excelente,
                    e.porcentaje_positivo
                FROM estadisticas_fundamento e
                JOIN jugadores j ON j.id = e.jugador_id
                WHERE e.partido_id = ?
                ORDER BY j.dorsal, e.fundamento
            """, (partido_id,)).fetchall()

        st.divider()
        st.subheader("📊 Rendimiento colectivo")

        if colectivos:
            resumen = [
                {
                    "Fundamento": fila[0],
                    "Acciones": fila[1],
                    "Errores": fila[2],
                    "Puntos": fila[3],
                }
                for fila in colectivos
            ]

            chv_tabla_centrada(
                resumen,
                use_container_width=True,
                hide_index=True
            )
        else:
            st.info("Este partido todavía no tiene estadísticas.")

        st.divider()
        st.subheader("👥 Rendimiento individual")

        if individuales:
            fundamentos = sorted(set(fila[3] for fila in individuales))

            fundamento_elegido = st.selectbox(
                "Filtrar por fundamento",
                ["Todos"] + fundamentos
            )

            detalle = []

            for fila in individuales:
                if (
                    fundamento_elegido != "Todos"
                    and fila[3] != fundamento_elegido
                ):
                    continue

                def mostrar(valor, porcentaje=False):
                    return valor

                registro = {
                    "Dorsal": fila[0],
                    "Jugador": fila[1],
                    "Posición": fila[2],
                    "Fundamento": fila[3],
                    "Acciones": mostrar(fila[4]),
                    "Errores": mostrar(fila[5]),
                    "Puntos": mostrar(fila[6]),
                    "Bloqueos recibidos": mostrar(fila[7]),
                    "% puntos": mostrar(fila[8], True),
                    "Eficiencia PDF": mostrar(fila[9], True),
                    "% excelente": mostrar(fila[10], True),
                    "% positivo": mostrar(fila[11], True),
                }

                detalle.append(registro)

            columnas_por_fundamento = {
                "Ataque": [
                    "Dorsal",
                    "Jugador",
                    "Posición",
                    "Acciones",
                    "Errores",
                    "Bloqueos recibidos",
                    "Puntos",
                    "% puntos",
                    "Eficiencia PDF",
                ],
                "Saque": [
                    "Dorsal",
                    "Jugador",
                    "Posición",
                    "Acciones",
                    "Errores",
                    "Puntos",
                ],
                "Recepción": [
                    "Dorsal",
                    "Jugador",
                    "Posición",
                    "Acciones",
                    "Errores",
                    "% excelente",
                    "% positivo",
                ],
                "Defensa": [
                    "Dorsal",
                    "Jugador",
                    "Posición",
                    "Acciones",
                    "Errores",
                    "% positivo",
                ],
                "Bloqueo": [
                    "Dorsal",
                    "Jugador",
                    "Posición",
                    "Errores",
                    "Puntos",
                ],
            }

            if fundamento_elegido in columnas_por_fundamento:
                columnas = columnas_por_fundamento[fundamento_elegido]

                detalle = [
                    {columna: registro[columna] for columna in columnas}
                    for registro in detalle
                ]

            chv_tabla_centrada(
                [
                    {
                        columna: valor
                        for columna, valor in fila.items()
                    }
                    for fila in detalle
                ],
                width="stretch",
                hide_index=True,
                column_config={
                            'Jugador': st.column_config.TextColumn(
                                'Jugador',
                    help='Nombre del jugador.',
                    width=300
                            ),
                            'Posición': st.column_config.TextColumn(
                                'Posición',
                    help='Posición habitual del jugador.',
                    width=110
                            ),
                            'Acciones': st.column_config.NumberColumn(
                                'Acciones',
                    help='Número total de acciones registradas en este fundamento.'
                            ),
                            'Errores': st.column_config.NumberColumn(
                                'Errores',
                    help='Acciones que terminaron en error, según el registro estadístico.'
                            ),
                            'Bloqueos recibidos': st.column_config.NumberColumn(
                                'Bloqueos recibidos',
                    help='Ataques que fueron bloqueados por el equipo contrario.'
                            ),
                            'Puntos': st.column_config.NumberColumn(
                                'Puntos',
                    help='Puntos directos conseguidos mediante este fundamento.'
                            ),
                            '% puntos': st.column_config.NumberColumn(
                                '% puntos',
                    help='Porcentaje de acciones que terminaron en punto: (puntos ÷ acciones) × 100.'
                            ),
                            'Eficiencia PDF': st.column_config.NumberColumn(
                                'Eficiencia PDF',
                    help='Eficiencia registrada en el informe original de Data Volley. No equivale necesariamente al porcentaje de puntos.'
                            ),
                        }
            )

            st.divider()
            st.subheader("🏆 Producción de puntos")

            puntos_jugadores = {}

            for fila in individuales:
                dorsal, nombre, _, fundamento, _, _, puntos, *_ = fila

                if fundamento not in ("Ataque", "Saque", "Bloqueo"):
                    continue

                etiqueta = f"#{dorsal} {nombre}"

                puntos_jugadores[etiqueta] = (
                    puntos_jugadores.get(etiqueta, 0)
                    + (puntos or 0)
                )

            if puntos_jugadores:
                ranking = [
                    {"Jugador": jugador, "Puntos": puntos}
                    for jugador, puntos in puntos_jugadores.items()
                ]

                ranking.sort(
                    key=lambda fila: fila["Puntos"],
                    reverse=True
                )

                st.bar_chart(
                    ranking,
                    x="Jugador",
                    y="Puntos",
                    horizontal=True
                )
        else:
            st.info("Todavía no hay estadísticas individuales.")










    # CHV1995_ANALISIS_TECNICO_INDIVIDUAL_V1
    st.divider()
    st.subheader("🧠 Análisis técnico individual")

    with conectar() as conexion_evaluaciones:
        evaluaciones = conexion_evaluaciones.execute(
            """
            SELECT j.dorsal, j.nombre, e.observaciones
            FROM evaluaciones_jugador e
            JOIN jugadores j ON j.id = e.jugador_id
            WHERE e.partido_id = ?
            ORDER BY j.dorsal
            """,
            (partido_id,),
        ).fetchall()

    if evaluaciones:
        st.caption(
            "Observaciones técnicas orientadas al desarrollo individual "
            "y a la mejora colectiva."
        )

        for dorsal, nombre, observacion in evaluaciones:
            with st.expander(f"#{dorsal} · {nombre}"):
                st.write(observacion)
    else:
        st.info(
            "Todavía no hay evaluaciones técnicas registradas "
            "para este partido."
        )

# CHV1995_AJUSTE_BANNER_PANELES_V2
st.markdown("""
<style>
.st-key-chv-resumen-panel,
.st-key-chv-actividad-panel,
.st-key-chv-radar-panel {
    margin-top: -18px !important;
}
</style>
""", unsafe_allow_html=True)


# CHV_RESUMEN_NUMEROS_V1
st.markdown("""
<style>
.st-key-chv-resumen-panel [class$="-value"] {
    white-space: nowrap !important;
    overflow-wrap: normal !important;
    word-break: normal !important;
    font-size: 30px !important;
    line-height: 1.2 !important;
}

.st-key-chv-resumen-panel [class$="-card"] {
    padding-left: 8px !important;
    padding-right: 8px !important;
    box-sizing: border-box !important;
}
</style>
""", unsafe_allow_html=True)
