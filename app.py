import streamlit as st
from utils.llm_parser import parse_receipt_image_with_gemini
from utils.db_utils import init_db, insert_expense, fetch_all_expenses
import json
import os

# Initialize DB
init_db()

st.set_page_config(page_title="Expense Tracker", page_icon="🧾", layout="centered")
st.title("🧾 Expense Tracker")

uploaded_file = st.file_uploader("Upload a receipt image", type=["jpg", "jpeg", "png"])

if uploaded_file:
    image_path = f"data/{uploaded_file.name}"
    with open(image_path, "wb") as f:
        f.write(uploaded_file.read())
    st.image(image_path, caption="Uploaded Receipt", width=400)

    if st.button("🪄 Extract info"):
        with st.spinner("Extracting data from receipt..."):
            result_text = parse_receipt_image_with_gemini(image_path)

        try:
            extracted_data = json.loads(result_text)
            st.session_state["extracted_data"] = extracted_data
        except Exception as e:
            st.error(f"Error parsing output: {e}")

# Editable Form
if "extracted_data" in st.session_state:
    st.subheader("✏️ Review & Edit Extracted Data")
    data = st.session_state["extracted_data"]

    store_name = st.text_input("Store Name", data.get("store_name", ""))
    date = st.text_input("Date", data.get("date", ""))

    st.markdown("#### Items")
    edited_items = []
    for i, item in enumerate(data.get("items", [])):
        st.markdown(f"**Item {i+1}**")
        name = st.text_input(f"Name {i+1}", item.get("name", ""), key=f"name_{i}")
        quantity = st.number_input(f"Quantity {i+1}", value=float(item.get("quantity", 1)), step=1.0, key=f"qty_{i}")
        price = st.number_input(f"Price {i+1}", value=float(item.get("price", 0)), step=0.01, key=f"price_{i}")
        edited_items.append({"name": name, "quantity": quantity, "price": price})

    total = st.number_input("Total", value=float(data.get("total", 0)), step=0.01)
    payment_method = st.text_input("Payment Method", data.get("payment_method", ""))

    if st.button("💾 Save to Database"):
        insert_expense(store_name, date, edited_items, total, payment_method)
        st.success("✅ Data saved successfully!")
        del st.session_state["extracted_data"]

st.markdown("---")
st.subheader("📊 Saved Expenses")
expenses = fetch_all_expenses()
if expenses:
    st.dataframe(expenses, width="stretch")
else:
    st.info("No expenses recorded yet.")
