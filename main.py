import streamlit as st

# 1. Configuración de datos (Las 5 preguntas)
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

# 2. Inicialización de variables de estado
if 'indice' not in st.session_state:
    st.session_state.indice = 0
    st.session_state.puntos = 0
    st.session_state.finalizado = False

# 3. Interfaz de Usuario
st.title("⚖️ Simulador de Oposiciones")

if not st.session_state.finalizado:
    pregunta_actual = st.session_state.preguntas[st.session_state.indice]
    
    # Barra de progreso
    progreso = (st.session_state.indice) / len(st.session_state.preguntas)
    st.progress(progreso)
    st.write(f"**Pregunta {st.session_state.indice + 1} de {len(st.session_state.preguntas)}**")

    # Mostrar enunciado
    st.subheader(pregunta_actual["enunciado"])
    
    # Formulario para evitar recargas molestas
    with st.form(key=f"form_{st.session_state.indice}"):
        respuesta = st.radio("Selecciona tu respuesta:", pregunta_actual["opciones"])
        boton_enviar = st.form_submit_button("Confirmar respuesta")

        if boton_enviar:
            if respuesta == pregunta_actual["correcta"]:
                st.success(f"✅ ¡Correcto! {pregunta_actual['explicacion']}")
                st.session_state.puntos += 1
            else:
                st.error(f"❌ Incorrecto. La respuesta era: {pregunta_actual['correcta']}")
                st.info(f"Nota: {pregunta_actual['explicacion']}")
            
            # Botón para pasar a la siguiente
            st.session_state.indice += 1
            
            if st.session_state.indice < len(st.session_state.preguntas):
                st.button("Siguiente pregunta ➡️")
            else:
                st.session_state.finalizado = True
                st.button("Ver resultados finales")

else:
    # Pantalla final de resultados
    st.balloons()
    st.header("¡Test Finalizado!")
    nota = (st.session_state.puntos / len(st.session_state.preguntas)) * 10
    st.metric("Tu Nota", f"{nota}/10", f"{st.session_state.puntos} aciertos")
    
    if st.button("Reiniciar Test"):
        st.session_state.indice = 0
        st.session_state.puntos = 0
        st.session_state.finalizado = False
        st.rerun()
