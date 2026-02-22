import streamlit as st
import random
from plyer import notification

# ------------------------------
# Streamlit OTP Generator App
# ------------------------------

st.title("🔑 OTP Generator")

# Button to generate OTP
if st.button("Generate OTP"):

    # Generate a 4-digit OTP
    otp = random.randint(1000, 9999)

    # Display OTP in Streamlit
    st.success(f"Your OTP is: {otp}")
    st.code(str(otp), language="text")

    # Send desktop notification
    notification.notify(
        title="✅ OTP Generated",
        message=f"Your OTP is: {otp}",
        app_name="OTP Generator",
        timeout=5  # Duration in seconds
    )