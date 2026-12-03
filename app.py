import streamlit as st
from openai import OpenAI

client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])
MODEL = "gpt-4o-mini"  # можно заменить на другую модель

def ask_ai(system_prompt, user_prompt):
    r = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.4,
    )
    return r.choices[0].message.content

st.set_page_config(page_title="Smart STEM Assistant", page_icon="🧪")
st.title("🧪 Smart STEM Assistant")
st.caption("Интеллектуальный помощник для STEM-образования")

subject = st.sidebar.selectbox(
    "Предмет", ["Математика", "Физика", "Химия", "Информатика", "Биология"])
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
                question))

# 2. Генерация задания и обратная связь
with tab2:
    topic = st.text_input("Тема для задания (например: «Закон Ома»)")
    if st.button("Сгенерировать задание") and topic.strip():
        st.session_state.task = ask_ai(
            "Ты составитель STEM-заданий. Пиши на русском. Выдай только условие "
            "задачи, без решения.",
            f"Предмет: {subject}. Тема: {topic}. Уровень: {level}.")
    if st.session_state.task:
        st.info(st.session_state.task)
        answer = st.text_area("Ваш ответ / решение:")
        if st.button("Проверить") and answer.strip():
            with st.spinner("Проверка..."):
                st.success(ask_ai(
                    "Ты преподаватель. Проверь решение ученика. Ответь на русском "
                    "по формату: 1) Оценка от 0 до 100; 2) Что верно; "
                    "3) Ошибки; 4) Подсказка для улучшения.",
                    f"Задание: {st.session_state.task}\nОтвет ученика: {answer}"))
