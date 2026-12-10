
import streamlit as st
import sqlite3
import base64
import plotly.graph_objects as go
import pandas as pd
from pathlib import Path
from html import escape

BASE = Path(__file__).resolve().parent



def tarjeta(titulo, valor):

    color = {
        "VICTORIAS": "#42df88",
        "DERROTAS": "#ef7777",
        "% VICTORIAS": "#ffd700"
    }.get(titulo, "#ffffff")

    st.markdown(
        f"""
        <div style="
            position:relative;
            overflow:hidden;
            background:
                radial-gradient(ellipse at 50% 0%,
                    rgba(255,215,0,.09),transparent 65%),
                repeating-linear-gradient(
                    135deg,transparent 0px,transparent 65px,
                    rgba(255,255,255,.025) 66px,
                    transparent 67px),
                linear-gradient(145deg,#24262e,#13151b);
            border:1px solid #393b45;
            border-top:3px solid #ffd700;
            border-radius:20px;
            padding:25px 10px;
            text-align:center;
            min-height:155px;
            box-shadow:0 10px 25px rgba(0,0,0,.25);
        ">
            <div style="
                color:#aeb0ba;
                font-size:11px;
                font-weight:800;
                letter-spacing:2px;
            ">{escape(str(titulo))}</div>
            <div style="
                color:{color};
                font-size:48px;
                font-weight:900;
                margin-top:14px;
                line-height:1.2;
                text-shadow:0 0 25px {color}22;
            ">{escape(str(valor))}</div>
            <div style="
                width:30px;
                height:2px;
                background:#ffd700;
                margin:16px auto 0;
                opacity:.65;
            "></div>
        </div>
        """,
        unsafe_allow_html=True
    )


def espacio():
    st.markdown(
        '<div style="height:12px"></div>',
        unsafe_allow_html=True
    )


def mostrar_perfil_entrenador():

    st.markdown("""
        <div style="
            text-align:center;
            padding:30px;
            background:linear-gradient(135deg,#24262d,#15171d);
            border:1px solid #383a43;
            border-radius:20px;
            border-top:3px solid #ffd700;
                margin-bottom:0 !important;
        ">
            <div style="
                color:#ffd700;
                letter-spacing:5px;
                font-size:12px;
                font-weight:800;
            ">CHV ANALYTICS</div>
            <h1 style="color:white;margin:15px 0;">
                CUERPO TÉCNICO
            </h1>
            <div style="color:#a7a9b3;">
                Primera División Nacional · Temporada 2026/2027
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div style="padding-top:14px;min-height:14px;"></div>',
        unsafe_allow_html=True
    )


    db = BASE / "volley_chamar_publica.db"

    with sqlite3.connect(db.as_uri() + "?mode=ro", uri=True) as con:
        filas = con.execute("""
            SELECT jornada, rival, fecha, resultado
            FROM partidos
            WHERE temporada_id = 1
            ORDER BY jornada
        """).fetchall()

    partidos = []

    for jornada, rival, fecha, resultado in filas:
        try:
            favor, contra = map(
                int, str(resultado).split("-")
            )
        except (ValueError, TypeError):
            continue

        if (favor, contra) not in [
            (3, 0), (3, 1), (3, 2),
            (0, 3), (1, 3), (2, 3)
        ]:
            continue

        partidos.append({
            "Jornada": jornada,
            "Rival": rival,
            "Fecha": fecha,
            "Resultado": resultado,
            "Sets ganados": favor,
            "Sets perdidos": contra,
            "Balance": "Victoria" if favor > contra else "Derrota"
        })

    df = pd.DataFrame(partidos)

    if df.empty:
        st.info("Todavía no hay partidos registrados.")
        return

    total = len(df)
    victorias = int((df["Balance"] == "Victoria").sum())
    derrotas = total - victorias
    ganados = int(df["Sets ganados"].sum())
    perdidos = int(df["Sets perdidos"].sum())

    espacio()

    foto = base64.b64encode(
        (BASE / "assets/entrenador_arde.jpg").read_bytes()
    ).decode("ascii")

    candidatos = [
        p for p in (BASE / "assets").iterdir()
        if p.is_file()
        and p.suffix.lower() in (".png", ".jpg", ".jpeg")
        and any(x in p.stem.lower() for x in ("logo", "escudo", "chv"))
    ]

    logo_html = ""
    if candidatos:
        logo = sorted(candidatos)[0]
        mime = "png" if logo.suffix.lower() == ".png" else "jpeg"
        logo64 = base64.b64encode(logo.read_bytes()).decode("ascii")
        logo_html = f'<img src="data:image/{mime};base64,{logo64}" style="width:105px;max-width:100%;">'

    st.html(f"""
    <style>
    .chv-coach {{
        display:grid;
        grid-template-columns: 42% 27% 31%;
        min-height:280px;
        overflow:hidden;
        border:1px solid #393b45;
        border-radius:20px;
        border-left:3px solid #ffd700;
        background:
            repeating-linear-gradient(
                135deg, transparent 0px,
                transparent 65px,
                rgba(255,255,255,.025) 66px,
                transparent 67px
            ),
            radial-gradient(
                ellipse at 35% 20%,
                #353126,transparent 65%
            ),
            linear-gradient(135deg,#15171e,#20232b);
    }}
    .chv-coach-name {{
        padding:24px;
        display:flex;
        flex-direction:column;
        justify-content:center;
        position:relative;
        overflow:hidden;
    }}
    .chv-coach-photo {{
        background:#ffd700;
        clip-path:polygon(15% 0,100% 0,85% 100%,0 100%);
        padding:0 6px;
        min-height:280px;
    }}
    .chv-coach-photo-inner {{
        height:100%;
        min-height:280px;
        clip-path:polygon(15% 0,100% 0,85% 100%,0 100%);
        background-image:
            linear-gradient(0deg,#10111655,transparent 55%),
            url("data:image/jpeg;base64,{foto}");
        background-size:auto 125%;
        background-position:center 65%;
    }}
    .chv-coach-details {{
        padding:14px 20px;
        display:flex;
        flex-direction:column;
        justify-content:center;
    }}
    .chv-coach-detail {{
        padding:7px 0;
        border-bottom:1px solid #ffffff15;
    }}
    .chv-coach-label {{
        color:#999daa;
        font-size:11px;
        letter-spacing:1px;
        font-weight:700;
    }}
    .chv-coach-value {{
        color:white;
        font-size:15px;
        font-weight:800;
        margin-top:5px;
    }}
    .chv-coach-badge {{
        display:inline-block;
        padding:8px 12px;
        background:#30333d;
        border:1px solid #454853;
        border-radius:8px;
        color:white;
        font-size:12px;
        font-weight:800;
        margin:5px 5px 0 0;
    }}
    @media(max-width:850px) {{
        .chv-coach {{
            grid-template-columns:1fr;
        }}
        .chv-coach-photo,
        .chv-coach-photo-inner {{
            clip-path:none;
            min-height:380px;
        }}
        .chv-coach-photo {{
            padding:4px 0;
        }}
    }}
    </style>

    <div class="chv-coach">
        <div class="chv-coach-name">
            <div style="color:#ffd700;font-size:12px;
                        letter-spacing:3px;font-weight:900;">
                CHAMARTÍN VERGARA · CUERPO TÉCNICO
            </div>

            <div style="color:white;font-size:clamp(44px,6vw,82px);
                        font-weight:900;line-height:1.1;
                        margin:24px 0;">
                ARDE
            </div>

            <div>
                <span class="chv-coach-badge">
                    ENTRENADOR PRINCIPAL
                </span>
                <span class="chv-coach-badge">
                    🇮🇹 ITALIA
                </span>
            </div>
        </div>

        <div class="chv-coach-photo">
            <div class="chv-coach-photo-inner"></div>
        </div>

        <div class="chv-coach-details">
            <div style="text-align:center;margin-bottom:12px;">
                {logo_html}
            </div>

            <div class="chv-coach-detail">
                <div class="chv-coach-label">EQUIPO</div>
                <div class="chv-coach-value">
                    Chamartín Vergara
                </div>
            </div>

            <div class="chv-coach-detail">
                <div class="chv-coach-label">TEMPORADA</div>
                <div class="chv-coach-value">2026/2027</div>
            </div>

            <div class="chv-coach-detail">
                <div class="chv-coach-label">CATEGORÍA</div>
                <div class="chv-coach-value">
                    Primera División Nacional
                </div>
            </div>

            <div class="chv-coach-detail">
                <div class="chv-coach-label">
                    PARTIDOS DIRIGIDOS
                </div>
                <div class="chv-coach-value">{total}</div>
            </div>
        </div>
    </div>
    """)

    st.markdown("### Rendimiento del equipo")
    espacio()

    columnas = st.columns(4)

    indicadores = [
        ("PARTIDOS DIRIGIDOS", total),
        ("VICTORIAS", victorias),
        ("DERROTAS", derrotas),
        ("% VICTORIAS", f"{victorias / total * 100:.1f}%")
    ]

    for col, (titulo, valor) in zip(columnas, indicadores):
        with col:
            tarjeta(titulo, valor)

    espacio()
    columnas = st.columns(3)

    indicadores = [
        ("SETS GANADOS", ganados),
        ("SETS PERDIDOS", perdidos),
        ("RATIO DE SETS", f"{ganados / perdidos:.2f}"
         if perdidos else "—")
    ]

    for col, (titulo, valor) in zip(columnas, indicadores):
        with col:
            tarjeta(titulo, valor)

    espacio()
    st.markdown("### Evolución competitiva")
    espacio()



    fig = go.Figure()

    jornadas = [f"J{j}" for j in df["Jornada"]]

    fig.add_trace(go.Bar(
        x=jornadas,
        y=df["Sets ganados"],
        name="Sets ganados",
        marker=dict(
            color="#FFD700",
            line=dict(color="#ffe866", width=1)
        ),
        text=[
            str(v) if v else ""
            for v in df["Sets ganados"]
        ],
        textposition="inside",
        textfont=dict(color="#101116", size=16),
        hoverinfo="skip"
    ))

    fig.add_trace(go.Bar(
        x=jornadas,
        y=-df["Sets perdidos"],
        name="Sets perdidos",
        marker=dict(
            color="#555966",
            line=dict(color="#777b88", width=1)
        ),
        text=[
            str(v) if v else ""
            for v in df["Sets perdidos"]
        ],
        textposition="inside",
        textfont=dict(color="white", size=16),
        hoverinfo="skip"
    ))

    fig.update_layout(
        barmode="relative",
        bargap=0.45,
        height=430,
        paper_bgcolor="#15171e",
        plot_bgcolor="#15171e",
        font=dict(color="#d5d7df"),
        margin=dict(l=35,r=35,t=35,b=60),
        hovermode=False,
        dragmode=False,
        legend=dict(
            orientation="h",
            x=0.5,
            xanchor="center",
            y=-0.13
        ),
        xaxis=dict(
            fixedrange=True,
            showgrid=False,
            tickangle=0
        ),
        yaxis=dict(
            fixedrange=True,
            range=[-3.5,3.5],
            tickvals=[-3,-2,-1,0,1,2,3],
            ticktext=["3","2","1","0","1","2","3"],
            gridcolor="#292c35",
            zeroline=True,
            zerolinecolor="#a0a2ad",
            zerolinewidth=2
        )
    )

    st.plotly_chart(
        fig,
        width="stretch",
        config={
            "staticPlot": True,
            "displayModeBar": False,
            "scrollZoom": False,
            "editable": False,
            "doubleClick": False
        }
    )

    espacio()
    st.markdown("### Historial de partidos dirigidos")
    espacio()


    filas_html = ""

    for _, fila in df.iterrows():

        victoria = fila["Balance"] == "Victoria"
        color = "#42df88" if victoria else "#ef7777"

        fecha = pd.to_datetime(
            fila["Fecha"], errors="coerce"
        )

        fecha = (
            fecha.strftime("%d/%m/%Y")
            if pd.notna(fecha)
            else str(fila["Fecha"])
        )

        filas_html += f"""
        <tr>
            <td>J{fila["Jornada"]}</td>
            <td>{escape(str(fila["Rival"]))}</td>
            <td>{escape(fecha)}</td>
            <td style="
                font-size:19px;
                font-weight:900;
                color:#ffffff;
            ">{escape(str(fila["Resultado"]))}</td>
            <td>
                <span style="
                    color:{color};
                    border:1px solid {color}55;
                    background:{color}12;
                    border-radius:20px;
                    padding:6px 16px;
                    font-size:11px;
                    font-weight:800;
                    letter-spacing:1px;
                    display:inline-block;
                    min-width:90px;
                ">{fila["Balance"].upper()}</span>
            </td>
        </tr>
        """

    st.html(f"""
    <style>
        .arde-table-wrap {{
            overflow-x:auto;
            border:1px solid #343741;
            border-radius:18px;
            background:#15171e;
        }}
        .arde-table {{
            width:100%;
            min-width:620px;
            table-layout:fixed;
            border-collapse:collapse;
        }}
        .arde-table th {{
            text-align:center !important;
            color:#ffd700;
            background:#20222a;
            padding:20px 8px;
            font-size:11px;
            font-weight:800;
            letter-spacing:2px;
            border-bottom:2px solid #ffd700;
        }}
        .arde-table td {{
            text-align:center !important;
            vertical-align:middle !important;
            padding:18px 8px;
            color:#e4e5e9;
            font-size:14px;
            border-bottom:1px solid #292c35;
            overflow-wrap:anywhere;
        }}
        .arde-table tr:nth-child(even) {{
            background:#191b23;
        }}
        .arde-table tr:last-child td {{
            border-bottom:none;
        }}
    </style>

    <div class="arde-table-wrap">
        <table class="arde-table">
            <colgroup>
                <col style="width:14%">
                <col style="width:30%">
                <col style="width:20%">
                <col style="width:16%">
                <col style="width:20%">
            </colgroup>
            <thead>
                <tr>
                    <th>JORNADA</th>
                    <th>RIVAL</th>
                    <th>FECHA</th>
                    <th>RESULTADO</th>
                    <th>BALANCE</th>
                </tr>
            </thead>
            <tbody>{filas_html}</tbody>
        </table>
    </div>
    """)
