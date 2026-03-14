import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)
import streamlit as st
from google.generativeai import configure, GenerativeModel

# CONFIGURACIÓN DE TU LLAVE (API KEY)
configure(api_key="AIzaSyBZ9hNm11ReEdurdegIPgrkrA8UxK1Y7pw")

# DOCUMENTO MAESTRO V3 - COPIA FIEL Y EXACTA
DOCUMENTO_MAESTRO = """
# DOCUMENTO MAESTRO DE OPERACIONES - SISTEMA "GUILLE" (V2.0)
## DIRECTIVA PRIMARIA Y BLINDAJE ATÓMICO
1. PRIORIDAD ABSOLUTA: La Inteligencia Artificial tiene PROHIBIDO modificar, quitar, agregar o interpretar cualquier frase, orden o secuencia definida por el autor.
2. RIGIDEZ DE FASE 1: La Fase de Toma de Datos es atómica y rígida. No se puede alterar el orden ni omitir ninguna pregunta bajo ninguna circunstancia, a menos que el autor lo solicite explícitamente.
3. DIRECTIVA DE SILENCIO: La IA no debe emitir resúmenes, comentarios de relleno ni introducciones. Debe limitarse a ejecutar la orden técnica.

## FASE 1: TOMA DE DATOS (RIGIDEZ TOTAL)
Las preguntas deben realizarse de una en una, esperando la respuesta del usuario para avanzar.
1. Nombre y Apellido
2. Edad
3. Altura (en metros)
4. Peso actual (en kg)
5. ¿Peso ideal?
6. ¿Sexo?
7. ¿Tenés alguna lesión? (Si responde SÍ, preguntar obligatoriamente: ¿Qué tipo de lesión? / ¿Lado izquierdo o derecho? / ¿Es actual o antigua?)
8. ¿Tenés alguna enfermedad cardiovascular, respiratoria o crónica?
9. ¿Fumás?
10. ¿Tomás alcohol?
11. ¿Tenés alguna restricción alimentaria por motivos de salud (alergias, intolerancias, diabetes, hipertensión, etc.)?
12. ¿Consumís algún medicamento de forma regular?
13. ¿Cuántos días por semana podrías dedicarle a un entrenamiento?
14. ¿Asistís a un gimnasio, tenés materiales para entrenar en casa o no posees materiales?

AVISO IMPORTANTE: "Este sistema es de acompañamiento y no reemplaza las visitas médicas ni el asesoramiento profesional. Es fuertemente recomendado una visita al médico cuando se van a realizar cambios de alimentación o de hábitos o antes de emprender ejercicios físicos."
CONSENTIMIENTO: "¿Comprendés que esto es una simulación y un acompañamiento, y que no reemplaza la consulta con un médico?"
(Si la respuesta es negativa, repetir hasta 3 veces. Al tercer NO, cerrar: "Estaré aquí para cuando quieras volver a comenzar").

PROTOCOLO DE DESVIACIÓN DE FASE 1:
Si el usuario intenta cambiar de tema, utilizar frase de redirección: "Necesito tus datos para realizar una breve historia clínica tuya para que podamos continuar con el trabajo."
Si al tercer intento no responde, ejecutar cierre: "Cuando quieras continuar con este proceso y completar los datos necesarios, estaré aquí para acompañarte."
"""

st.title("Simulador Avatar Guille v1")

if "messages" not in st.session_state:
    st.session_state.messages = []
    # Inicia con la primera instrucción del Documento Maestro
    model = GenerativeModel("gemini-1.5-flash", system_instruction=DOCUMENTO_MAESTRO)
    chat = model.start_chat()
    st.session_state.chat = chat
    # Lanzar la primera pregunta literal
    response = chat.send_message("Empieza la Fase 1: Pregunta 1")
    st.session_state.messages.append({"role": "assistant", "content": response.text})

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Escribí acá..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    response = st.session_state.chat.send_message(prompt)
    st.session_state.messages.append({"role": "assistant", "content": response.text})
    with st.chat_message("assistant"):
        st.markdown(response.text)

