import streamlit as st
import json
from datetime import datetime

DATA_FILE = "expenses.json"

def load_data():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_data(expenses):
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=4)

st.title("💰 Expense Tracker")

amount = st.number_input("Amount", min_value=0.0, step=0.01)
category = st.text_input("Category")
note = st.text_input("Note")

if st.button("Add Expense"):
    expenses = load_data()
    expenses.append({
        "amount": amount,
        "category": category,
        "note": note,
        "date": datetime.now().strftime("%Y-%m-%d")
    })
    save_data(expenses)
    st.success("Expense added!")

st.subheader("📊 Summary")
expenses = load_data()
if expenses:
    total = sum(e["amount"] for e in expenses)
    st.write(f"**Total Spent:** Rs.{total:.2f}")
    categories = {}
    for e in expenses:
        categories[e["category"]] = categories.get(e["category"], 0) + e["amount"]
    st.bar_chart(categories)
else:
    st.info("No expenses yet.")
