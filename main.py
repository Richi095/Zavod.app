import streamlit as st
import pandas as pd
from datetime import datetime

# Настройка внешнего вида (мобильная версия)
st.set_page_config(page_title="Бетон Завод", layout="centered")

# --- СТИЛИЗАЦИЯ ПОД МОБИЛЬНОЕ ПРИЛОЖЕНИЕ ---
st.markdown("""
    <style>
    .main { background-color: #f5f5f5; }
    .stButton>button { width: 100%; border-radius: 10px; height: 3em; background-color: #007bff; color: white; }
    .order-card { background-color: white; padding: 15px; border-radius: 10px; border-left: 5px solid #007bff; margin-bottom: 10px; box-shadow: 2px 2px 5px rgba(0,0,0,0.1); }
    </style>
    """, unsafe_allow_html=True)

# Инициализация данных (в реальности тут будет связь с Google Таблицей)
if 'db' not in st.session_state:
    st.session_state.db = []

st.title("🏗 Бетон Завод")

# Меню переключения ролей
tab1, tab2 = st.tabs(["📝 Бухгалтерия (Ввод)", "🚛 Водители (План)"])

# --- ВКЛАДКА БУХГАЛТЕРИИ ---
with tab1:
    st.subheader("Создать заявку")
    with st.form("order_form", clear_on_submit=True):
        obj = st.text_input("📍 Куда (Объект)", placeholder="Сухой порт")
        grade = st.selectbox("💎 Марка бетона", ["М100", "М150", "М200", "М250", "М300", "М350", "М400"])
        vol = st.number_input("📏 Кубатура (м³)", min_value=0.0, step=0.5)
        
        driver_list = ["Иванов Иван", "Алексей", "Водитель 3", "Водитель 4", "Водитель 5", "Водитель 6", "Водитель 7", "Водитель 8", "Водитель 9", "Водитель 10"]
        driver = st.selectbox("👤 Водитель", driver_list)
        invoice = st.text_input("📄 Номер накладной #")
        
        if st.form_submit_button("✅ ОТПРАВИТЬ ЗАЯВКУ"):
            new_data = {"Время": datetime.now().strftime("%H:%M"), "Объект": obj, "Марка": grade, "Объем": vol, "Водитель": driver, "Накладная": invoice}
            st.session_state.db.append(new_data)
            st.success("Заявка добавлена!")

    # Кнопка Excel
    if st.session_state.db:
        df = pd.DataFrame(st.session_state.db)
        excel_data = df.to_csv(index=False).encode('utf-8-sig')
        st.download_button("📥 Скачать отчет (Excel)", excel_data, "otchet.csv", "text/csv")

# --- ВКЛАДКА ВОДИТЕЛЕЙ ---
with tab2:
    st.subheader("Список рейсов на сегодня")
    if not st.session_state.db:
        st.info("Заявок пока нет")
    else:
        # Группировка для оператора (сколько всего бетона)
        df = pd.DataFrame(st.session_state.db)
        st.markdown(f"**ИТОГО ЗА ДЕНЬ:** {df['Объем'].sum()} м³")
        
        for item in reversed(st.session_state.db):
            st.markdown(f"""
            <div class="order-card">
                <b>📍 {item['Объект']}</b><br>
                Марка: {item['Марка']} | Объем: {item['Объем']} м³<br>
                👤 Водитель: {item['Водитель']}<br>
                🧾 Накладная: #{item['Накладная']} <small>({item['Время']})</small>
            </div>
            """, unsafe_allow_html=True)
