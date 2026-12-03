import streamlit as st
from google import genai
from google.genai import types

# Инициализация клиента с ключом из секретов Streamlit
client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
MODEL = "gemini-2.5-flash"  # Быстрая и актуальная модель (можно заменить на gemini-2.5-pro)

def ask_ai(system_prompt, user_prompt):
    response = client.models.generate_content(
        model=MODEL,
        contents=user_prompt,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.4,
        ),
    )
    return response.text

st.set_page_config(page_title="Smart STEM Assistant", page_icon="🧪")
st.title("🧪 Smart STEM Assistant")
st.caption("Интеллектуальный помощник для STEM-образования")

subject = st.sidebar.selectbox(
    "Предмет", ["Математика", "Физика", "Химия", "Информатика", "Биология"]
)
level = st.sidebar.selectbox("Уровень", ["Базовый", "Средний", "Продвинутый"])

if "task" not in st.session_state:
    st.session_state.task = ""

tab1, tab2 = st.tabs(["💬 AI Tutor", "📝 Задание и проверка"])

# 1. Приём вопроса и ответ ИИ
with tab1:
    question = st.text_area("Задайте вопрос по теме:")
    if st.button("Получить ответ") and question.strip():
        with st.spinner("ИИ думает..."):
            st.markdown(ask_ai(
                f"Ты учитель-тьютор по предмету «{subject}». Объясняй на русском "
                f"языке, пошагово, с примером, уровень ученика: {level}.",
                question
            ))

# 2. Генерация задания и обратная связь
with tab2:
    topic = st.text_input("Тема для задания (например: «Закон Ома»)")
    if st.button("Сгенерировать задание") and topic.strip():
        with st.spinner("Генерация задания..."):
            st.session_state.task = ask_ai(
                "Ты составитель STEM-заданий. Пиши на русском. Выдай только условие "
                "задачи, без решения.",
                f"Предмет: {subject}. Тема: {topic}. Уровень: {level}."
            )
    if st.session_state.task:
        st.info(st.session_state.task)
        answer = st.text_area("Ваш ответ / решение:")
        if st.button("Проверить") and answer.strip():
            with st.spinner("Проверка..."):
                st.success(ask_ai(
                    "Ты преподаватель. Проверь решение ученика. Ответь на русском "
                    "по формату: 1) Оценка от 0 до 100; 2) Что верно; "
                    "3) Ошибки; 4) Подсказка для улучшения.",
                    f"Задание: {st.session_state.task}\nОтвет ученика: {answer}"
                ))