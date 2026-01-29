import streamlit as st

# Configuración de página
st.set_page_config(page_title="Simulador Oposiciones", page_icon="⚖️")

# 1. Datos del Test
if 'preguntas' not in st.session_state:
    st.session_state.preguntas = [
        {
            "enunciado": "¿Cuáles son los valores superiores del ordenamiento jurídico según el Art. 1.1 de la CE?",
            "opciones": ["Libertad, justicia, igualdad y dignidad", "Libertad, justicia, igualdad y pluralismo político", "Solidaridad e igualdad", "Monarquía y soberanía"],
            "correcta": "Libertad, justicia, igualdad y pluralismo político",
            "explicacion": "El artículo 1.1 establece: libertad, justicia, igualdad y pluralismo político.",
            "nivel": 1
        },
        {
            "enunciado": "¿Quién resuelve las dudas en el orden de sucesión a la Corona según el Art. 57.5?",
            "opciones": ["El Tribunal Supremo", "El Gobierno", "Las Cortes Generales", "El Consejo de Estado"],
            "correcta": "Las Cortes Generales",
            "explicacion": "Se resolverán mediante Ley Orgánica por las Cortes Generales.",
            "nivel": 3
        },
        {
            "enunciado": "¿Qué derecho es susceptible de recurso de amparo ante el Tribunal Constitucional?",
            "opciones": ["Derecho a la vivienda", "Protección de la salud", "Libertad de cátedra", "Propiedad privada"],
            "correcta": "Libertad de cátedra",
            "explicacion": "Solo los derechos de los Arts. 14 al 29 (y objeción de conciencia) tienen amparo.",
            "nivel": 4
        },
        {
            "enunciado": "¿Ante quién rinde cuentas anualmente el Defensor del Pueblo?",
            "opciones": ["Ante el Rey", "Ante el Presidente", "Ante las Cortes Generales", "Ante el CGPJ"],
            "correcta": "Ante las Cortes Generales",
            "explicacion": "Es el alto comisionado de las Cortes Generales (Art. 54 CE).",
            "nivel": 2
        },
        {
            "enunciado": "¿Cuál es el plazo máximo ordinario de la detención preventiva?",
            "opciones": ["Máximo de 72 horas", "48 horas", "24 horas", "72 horas prorrogables"],
            "correcta": "Máximo de 72 horas",
            "explicacion": "El Art. 17.2 establece el límite de 72 horas.",
            "nivel": 3
        }
    ]

# 2. Inicialización de estados
if 'indice' not in st.session_state:
    st.session_state.indice = 0
    st.session_state.puntos = 0
    st.session_state.respondido = False
    st.session_state.finalizado = False

# 3. Interfaz
st.title("⚖️ Evaluador Jurídico")
st.divider()

if not st.session_state.finalizado:
    progreso = st.session_state.indice / len(st.session_state.preguntas)
    st.progress(progreso)
    
    pregunta = st.session_state.preguntas[st.session_state.indice]
    st.subheader(f"Pregunta {st.session_state.indice + 1}:")
    st.write(pregunta["enunciado"])

    # Formulario de respuesta
    with st.form(key=f"quiz_form_{st.session_state.indice}"):
        seleccion = st.radio("Elige la opción correcta:", pregunta["opciones"], index=0)
        submit = st.form_submit_button("Confirmar Respuesta")
        
        if submit:
            st.session_state.respondido = True
            if seleccion == pregunta["correcta"]:
                st.session_state.puntos += 1
                st.session_state.last_result = "success"
            else:
                st.session_state.last_result = "error"

    # Feedback y Navegación (FUERA del formulario)
    if st.session_state.respondido:
        if st.session_state.last_result == "success":
            st.success(f"✅ ¡Correcto! {pregunta['explicacion']}")
        else:
            st.error(f"❌ Incorrecto. La respuesta era: {pregunta['correcta']}")
            st.info(f"Explicación: {pregunta['explicacion']}")
        
        if st.button("Siguiente Pregunta ➡️"):
            if st.session_state.indice < len(st.session_state.preguntas) - 1:
                st.session_state.indice += 1
                st.session_state.respondido = False
                st.rerun()
            else:
                st.session_state.finalizado = True
                st.rerun()

else:
    # Pantalla de Puntuación Final
    st.balloons()
    st.header("📊 Resultado del Examen")
    
    total = len(st.session_state.preguntas)
    score = st.session_state.puntos
    porcentaje = (score / total) * 100
    
    col1, col2 = st.columns(2)
    col1.metric("Aciertos", f"{score} / {total}")
    col2.metric("Nota Final", f"{porcentaje:.1f}%")

    if porcentaje >= 50:
        st.success("🎉 ¡Apto! Tienes buenos conocimientos de la base constitucional.")
    else:
        st.warning("📚 Sigue repasando. La constancia es la clave en la oposición.")

    if st.button("Repetir Examen"):
        st.session_state.indice = 0
        st.session_state.puntos = 0
        st.session_state.respondido = False
        st.session_state.finalizado = False
        st.rerun()
