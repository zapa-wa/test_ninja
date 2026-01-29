import streamlit as st

# Configuración de la página
st.set_page_config(page_title="Simulador de Oposiciones", page_icon="⚖️")

# Estilo personalizado
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stButton>button { width: 100%; border-radius: 5px; height: 3em; background-color: #007bff; color: white; }
    </style>
    """, unsafe_allow_html=True)

st.title("⚖️ Test de Constitución Española")
st.subheader("Simulador de Examen Profesional para Oposiciones")

# Preguntas
preguntas = [
    {
        "enunciado": "¿Cuáles son los valores superiores del ordenamiento jurídico según el Art. 1.1 de la CE?",
        "opciones": ["Libertad, justicia, igualdad y dignidad", "Libertad, justicia, igualdad y pluralismo político",
                     "Solidaridad e igualdad", "Monarquía y soberanía"],
        "correcta": "Libertad, justicia, igualdad y pluralismo político",
        "explicacion": "El artículo 1.1 establece taxativamente: libertad, justicia, igualdad y pluralismo político.",
        "nivel": 1
    },
    # Puedes añadir aquí las otras preguntas siguiendo el mismo formato
]

if 'puntos' not in st.session_state:
    st.session_state.puntos = 0
    st.session_state.respondidas = 0

for i, p in enumerate(preguntas):
    with st.expander(f"Pregunta {i + 1} - Nivel {p['nivel']}", expanded=True):
        st.write(p['enunciado'])
        res = st.radio("Selecciona una opción:", p['opciones'], key=f"p{i}")

        if st.button(f"Confirmar Pregunta {i + 1}"):
            if res == p['correcta']:
                st.success(f"✅ ¡Correcto! {p['explicacion']}")
                st.session_state.puntos += 1
            else:
                st.error(f"❌ Incorrecto. La respuesta correcta era: {p['correcta']}")
            st.session_state.respondidas += 1

if st.session_state.respondidas > 0:
    st.metric("Tu Puntuación", f"{st.session_state.puntos} / {len(preguntas)}")