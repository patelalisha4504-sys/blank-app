
import streamlit as st

st.title("🍦 ICE CREAM PARLOUR")

name = st.text_input("Enter customer name:")

item = st.selectbox(
    "Select Ice Cream:",
    ["Vanilla", "Chocolate", "Strawberry"]
)

qty = st.number_input(
    "Enter quantity:",
    min_value=1,
    step=1
)

if item == "Vanilla":
    price = 50
elif item == "Chocolate":
    price = 70
else:
    price = 60

total = price * qty

if st.button("Generate Bill"):

    if name.strip() == "":
        st.warning("Please enter customer name.")
    else:
        st.success("===== CUSTOMER BILL =====")

        st.write("Customer Name:", name)
        st.write("Ice Cream:", item)
        st.write("Price: Rs.", price)
        st.write("Quantity:", qty)

        st.subheader(f"Total: Rs. {total}")

        st.success("Thank You! Visit Again! 🍦")
