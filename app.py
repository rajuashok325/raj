import streamlit as st
from model import forecast_price
from translations import translations

# Language selection
user_lang = st.selectbox("🌐 Select Language", ["English", "Tamil", "Hindi"])
lang_dict = translations[user_lang]

st.title(lang_dict["title"])

# State, District selection
state = st.selectbox(lang_dict["select_state"], ["Tamil Nadu"])
district = st.selectbox(lang_dict["select_district"], [
    "Chennai", "Coimbatore", "Madurai", "Trichy", "Salem", "Erode", "Tiruppur"
])

# Crop category + sub-type selection
crop_category = st.selectbox(lang_dict["crop_category"], ["Paddy", "Vegetables", "Cereals"])

if crop_category == "Paddy":
    crop = st.selectbox(lang_dict["select_crop"], ["IR64", "Ponni", "Basmati", "Samba"])
elif crop_category == "Vegetables":
    crop = st.selectbox(lang_dict["select_crop"], ["Tomato", "Brinjal", "Ladies Finger", "Carrot"])
elif crop_category == "Cereals":
    crop = st.selectbox(lang_dict["select_crop"], ["Wheat", "Maize", "Ragi", "Barley"])
else:
    crop = st.text_input(lang_dict["select_crop"])

# Quantity and Investment
quantity = st.number_input(lang_dict["quantity"], min_value=1, step=1)
investment = st.number_input(lang_dict["investment"], min_value=0, step=100)

# Sale type
sale_type = st.selectbox(lang_dict["sale_type"], ["Wholesale", "Retail"])

# Run forecast
if st.button(lang_dict["predict"]):
    result = forecast_price(state, district, crop)

    if isinstance(result, (int, float)):
        if sale_type == "Wholesale":
            sale_price = result * 0.9   # 10% less
        else:
            sale_price = result * 1.15  # 15% more

        total_income = sale_price * quantity
        profit_loss = total_income - investment

        if user_lang == "Tamil":
            message = (
                f"இன்றைய {sale_type} விலை: ₹{int(sale_price)}/kg.\n"
                f"நீங்கள் {quantity} kg கொண்டு வந்துள்ளீர்கள்.\n"
                f"மொத்த வருமானம்: ₹{int(total_income)}.\n"
                f"லாபம்: ₹{int(profit_loss)}."
            )
        elif user_lang == "Hindi":
            message = (
                f"आज का {sale_type} मूल्य: ₹{int(sale_price)}/kg.\n"
                f"आपने {quantity} किलो लाया है.\n"
                f"कुल आय: ₹{int(total_income)}.\n"
                f"लाभ: ₹{int(profit_loss)}."
            )
        else:
            message = (
                f"Today's {sale_type} price: ₹{int(sale_price)}/kg.\n"
                f"You have brought {quantity} kg.\n"
                f"Total income: ₹{int(total_income)}.\n"
                f"Profit/Loss: ₹{int(profit_loss)}."
            )
    else:
        if user_lang == "Tamil":
            message = (
                f"தேர்ந்தெடுத்த பயிர்: {crop}.\n"
                f"முன்னறிவிப்பு இல்லை, ஏனெனில் சமீபத்திய சந்தை தரவு {district}, {state} பகுதியில் கிடைக்கவில்லை அல்லது போதுமானதாக இல்லை."
            )
        elif user_lang == "Hindi":
            message = (
                f"चुनी हुई फसल: {crop}.\n"
                f"पूर्वानुमान उपलब्ध नहीं है क्योंकि हाल का मंडी डेटा {district}, {state} के लिए अनुपलब्ध या अपर्याप्त है."
            )
        else:
            message = (
                f"Selected crop: {crop}.\n"
                f"No forecast available because recent mandi data is missing or insufficient for {district}, {state}."
            )

    st.success(message)





