import streamlit as st

# Title
st.title("🍛 Biryani Ordering App")
st.write("Welcome! Choose your favorite meal and place your order below.")

# Choose main category
order_type = st.selectbox("What would you like to order?", ["Select", "Biryani", "Combos"])

# Function to confirm order
def confirm_order(item, price, servings):
    total = price * servings
    st.success(f"✅ Order Confirmed: {servings}x {item} — Total ₹{total}")
    st.info("🚚 Your order will be delivered in 45 minutes.")

# Biryani section
if order_type == "Biryani":
    biryani_type = st.radio("Choose type:", ["Veg", "Non-Veg"])
    if biryani_type == "Veg":
        menu = {
            "Paneer Biryani": 150,
            "Mushroom Biryani": 100,
            "Mix Veggies Biryani": 120
        }
    else:
        menu = {
            "Chicken Biryani": 200,
            "Mutton Biryani": 250,
            "Beef Biryani": 300
        }

    item = st.selectbox("Select your Biryani", list(menu.keys()))
    servings = st.number_input("How many servings?", min_value=1, step=1)
    if st.button("Place Order"):
        confirm_order(item, menu[item], servings)

# Combo section
elif order_type == "Combos":
    menu = {
        "Veg Combo": 300,
        "Non-Veg Combo": 500,
        "Family Combo": 1000
    }

    item = st.selectbox("Select your Combo", list(menu.keys()))
    servings = st.number_input("How many servings?", min_value=1, step=1)
    if st.button("Place Order"):
        confirm_order(item, menu[item], servings)
