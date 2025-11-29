import streamlit as st
from PIL import Image

# --- CONFIGURACIÓN DE LA PÁGINA ---
st.set_page_config(
    page_title="FLEMAXX DATE IDEAS",
    page_icon="🌸",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# --- ESTILOS CSS (PARA QUE SE VEA NEGRO Y NEÓN) ---
st.markdown("""
    <style>
    /* Fondo negro */
    .stApp {
        background-color: #000000;
    }
    /* Textos generales blancos */
    p, h1, h2, h3 {
        color: white;
    }
    /* Título principal neón */
    .neon-title {
        color: #C568F8;
        text-align: center;
        font-family: 'Courier New', Courier, monospace;
        font-weight: bold;
        font-size: 40px;
        text-shadow: 0 0 10px #C568F8;
    }
    .neon-sub {
        color: #FF69B4;
        text-align: center;
        font-family: Arial, sans-serif;
        font-weight: bold;
        font-size: 25px;
        margin-bottom: 20px;
    }
    /* Botones personalizados */
    div.stButton > button {
        background-color: #1A1A1A;
        color: #C568F8;
        border: 2px solid #FF69B4;
        border-radius: 15px;
        font-weight: bold;
        width: 100%;
        transition: 0.3s;
    }
    div.stButton > button:hover {
        background-color: #C568F8;
        color: white;
        border-color: white;
        box-shadow: 0 0 15px #E070FF;
    }
    /* Caja de resultado */
    .result-box {
        background-color: #1A1A1A;
        border: 2px solid #C568F8;
        border-radius: 15px;
        padding: 20px;
        text-align: center;
        color: #FF69B4;
        font-size: 18px;
        font-weight: bold;
        margin-top: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# --- VARIABLES DE ESTADO (MEMORIA) ---
if 'opcion_seleccionada' not in st.session_state:
    st.session_state.opcion_seleccionada = None

# --- DICCIONARIO DE OPCIONES ---
opciones = {
            "chill": (
                " CHILL???\n\n"
                "• Minigolf\n"
                "• Ver pelis / pasear por la ciudad + playlist \n"
                "• Sentarnos en una plaza\n"
                "• Escribir cartas y leerlas después¿ \n"
                "• Comprar snacks al azar en el súper y probarlos a ciegas.\n"
                "• Meternos a una clase de algo o ir a un bar \n\n"
                "(todas son recomendaciones de chatgpt) lol"
            ),
            "planes": (
                " PLANES UN POCO + LARGOS\n\n"
                "• Porongo \n"
                "• Buena vista\n"
                "• Ateneo del campo (cafe en la guardia) \n"
                "• Airbnb por unas horas"
            ),
            "cenas": (
                " CENAS\n\n"
                "Cualquier restaurante en M40, Patio, Brisas.\n"
                "• Pasta madre \n"
                "• Bravissimo \n"
                "• La cabrera \n\n"
                "(tengo más en mis guardados de tt,\nlo que se le antoje a la frentona en el momento)"
            ),
            "cafe": (
                " CAFECITOS\n\n"
                "• El Orquideario \n"
                "• La tribu\n"
                "• Cornelia\n"
                "• Botánica \n"
                "• Casa cero\n\n"
                "(y tengo más en mis guardados de tt)"
            )
        }

# --- ENCABEZADO ---
col_logo, col_title = st.columns([1, 4])
with col_logo:
    st.write("🌸") # Puedes poner st.image("logo.jpg") si lo subes
with col_title:
    st.markdown('<div class="neon-title">FLEMAXX – FLA</div>', unsafe_allow_html=True)
    st.markdown('<div class="neon-sub">DATE IDEAS</div>', unsafe_allow_html=True)

st.markdown("---")

# --- ÁREA PRINCIPAL ---
# Mostramos la imagen principal (simulada)
# Si quieres usar tus fotos, tendrás que ponerlas en la misma carpeta
try:
    if st.session_state.opcion_seleccionada is None:
        # Imagen por defecto (o un placeholder morado si no hay imagen)
        st.image("Purple.jpeg", use_column_width=True) 
    else:
        # Aquí mostramos el texto sobre un fondo oscuro (simulado con la caja CSS)
        texto = opciones[st.session_state.opcion_seleccionada]
        st.markdown(f'<div class="result-box">{texto.replace(chr(10), "<br>")}</div>', unsafe_allow_html=True)
except:
    st.warning("⚠️ Sube las imágenes 'Purple.jpeg' a la carpeta para verlas.")


# --- SPOTIFY LINK ---
st.link_button("🎵 Para que escuchés mientras\n"
                  "ves las opciones zzz 🎵", "https://open.spotify.com/playlist/2vxyVEQ7k1vYjeCOI1oKEK?si=cd3638525eba431d", use_container_width=True)

st.write("") # Espacio

# --- BOTONES DE OPCIONES ---
col1, col2 = st.columns(2)
with col1:
    if st.button("CHILL???"):
        st.session_state.opcion_seleccionada = "chill"
        st.rerun()
    if st.button(" CENAS "):
        st.session_state.opcion_seleccionada = "cenas"
        st.rerun()

with col2:
    if st.button(" PLANES + LARGOS"):
        st.session_state.opcion_seleccionada = "planes"
        st.rerun()
    if st.button(" CAFECITOSS"):
        st.session_state.opcion_seleccionada = "cafe"
        st.rerun()

# Botón limpiar (Centrado abajo)
st.write("")
if st.button("🗑️ LIMPIAR PANTALLA"):
    st.session_state.opcion_seleccionada = None
    st.rerun()