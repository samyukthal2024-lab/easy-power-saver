import streamlit as st
from gtts import gTTS
import io

st.set_page_config(page_title="Simple Power Saver", page_icon="⚡", layout="centered")

st.markdown("""
<style>
    .big-font { font-size: 22px !important; font-weight: bold; }
    .green-box {
        background-color: #d4edda; color: #155724; padding: 20px;
        border-radius: 12px; border-left: 8px solid #28a745; margin: 10px 0;
    }
    .red-box {
        background-color: #f8d7da; color: #721c24; padding: 20px;
        border-radius: 12px; border-left: 8px solid #dc3545; margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

def speak_text(text, lang_code):
    tts = gTTS(text=text, lang=lang_code, slow=False)
    audio_bytes = io.BytesIO()
    tts.write_to_fp(audio_bytes)
    audio_bytes.seek(0)
    st.audio(audio_bytes, format="audio/mp3")

# --- LANGUAGE TOGGLE ---
lang = st.radio("🌐 Choose Language / ಭಾಷೆ ಆಯ್ಕೆಮಾಡಿ:", ["English", "ಕನ್ನಡ (Kannada)"], horizontal=True)
is_kn = lang == "ಕನ್ನಡ (Kannada)"
voice_lang = "kn" if is_kn else "en"

st.title("⚡ " + ("ಮನೆ ವಿದ್ಯುತ್ ಬಿಲ್ & ಉಳಿತಾಯ" if is_kn else "Easy Home Power & Money Saver"))
st.write("ಕರೆಂಟ್ ಬಗ್ಗೆ ಏನೂ ತಿಳಿಯದಿದ್ದರೂ ಸುಲಭವಾಗಿ ಬಳಸಿ!" if is_kn else "No watts, no math—just tap what you use at home!")

def estimate_bill(units):
    if units <= 200:
        return 0, True
    bill = (100 * 4.75) + (100 * 6.50) + ((units - 200) * 8.20)
    return round(bill), False

tab1, tab2, tab3 = st.tabs([
    "🏠 " + ("ನನ್ನ ಮನೆ ಅಂದಾಜು" if is_kn else "1. Home Estimator"),
    "🔢 " + ("ಮೀಟರ್ ರೀಡಿಂಗ್" if is_kn else "2. Meter Reading"),
    "💰 " + ("ಹಣ ಉಳಿಸಿ" if is_kn else "3. Save Money")
])

# ==========================================
# TAB 1: TAP APPLIANCES
# ==========================================
with tab1:
    st.subheader("ನಿಮ್ಮ ಮನೆಯಲ್ಲಿ ಎಷ್ಟು ವಸ್ತುಗಳಿವೆ?" if is_kn else "Tap + or - for items in your house:")

    col1, col2 = st.columns(2)
    with col1:
        fans = st.number_input("🌀 " + ("ಫ್ಯಾನ್ (Fans)" if is_kn else "Fans"), 0, 15, 2)
        lights = st.number_input("💡 " + ("ಲೈಟ್ (LED Lights)" if is_kn else "Lights"), 0, 25, 4)
        tv = st.number_input("📺 " + ("ಟಿವಿ (TV)" if is_kn else "TV"), 0, 5, 1)
    with col2:
        fridge = st.number_input("🧊 " + ("ಫ್ರಿಡ್ಜ್ (Fridge)" if is_kn else "Fridge"), 0, 3, 1)
        geyser = st.number_input("🚿 " + ("ಗೀಸರ್ (Water Heater)" if is_kn else "Water Heater / Geyser"), 0, 4, 1)
        ac = st.number_input("❄️ " + ("ಎಸಿ (AC)" if is_kn else "AC"), 0, 5, 0)

    usage_level = st.select_slider(
        "⏰ " + ("ದಿನಕ್ಕೆ ಎಷ್ಟು ಹೊತ್ತು ಬಳಸುತ್ತೀರಿ?" if is_kn else "How much do you use them daily?"),
        options=["Little (ಕಡಿಮೆ)", "Normal (ಸಾಧಾರಣ)", "Heavy (ಹೆಚ್ಚು)"],
        value="Normal (ಸಾಧಾರಣ)"
    )

    multiplier = 0.7 if "Little" in usage_level else (1.0 if "Normal" in usage_level else 1.4)
    monthly_units = round(((fans * 18) + (lights * 5) + (tv * 15) + (fridge * 45) + (geyser * 45) + (ac * 120)) * multiplier)
    bill_amount, is_free = estimate_bill(monthly_units)

    st.divider()
    if is_free:
        st.markdown(f"""
        <div class="green-box">
            <h3>✅ {"ಶುಭ ಸುದ್ದಿ! ನಿಮ್ಮ ಬಿಲ್ ₹0 ಆಗಿರಬಹುದು" if is_kn else "GREAT NEWS! Likely ₹0 Bill"}</h3>
            <p class="big-font">{monthly_units} {"ಯೂನಿಟ್‌ಗಳು" if is_kn else "Units / Month"}</p>
            <p>{"ನೀವು 200 ಯೂನಿಟ್ ಒಳಗಿದ್ದೀರಿ (ಉಚಿತ ಮಿತಿ)." if is_kn else "You are safely under the 200-unit free limit!"}</p>
        </div>
        """, unsafe_allow_html=True)
        voice_msg = (
            f"ಶುಭ ಸುದ್ದಿ! ನಿಮ್ಮ ತಿಂಗಳ ಬಳಕೆ {monthly_units} ಯೂನಿಟ್ ಮಾತ್ರ. ನೀವು 200 ಯೂನಿಟ್ ಒಳಗಿರುವುದರಿಂದ ನಿಮ್ಮ ಬಿಲ್ ಸೊನ್ನೆ ರೂಪಾಯಿ ಆಗಿರುತ್ತದೆ."
            if is_kn else
            f"Great news! You are using only {monthly_units} units per month. Since you are under 200 units, your bill is zero rupees."
        )
    else:
        st.markdown(f"""
        <div class="red-box">
            <h3>⚠️ {"ಎಚ್ಚರಿಕೆ! ಅಂದಾಜು ಬಿಲ್:" if is_kn else "HIGH USAGE! Estimated Bill:"} ₹{bill_amount}</h3>
            <p class="big-font">{monthly_units} {"ಯೂನಿಟ್‌ಗಳು" if is_kn else "Units / Month"}</p>
            <p>{"200 ಯೂನಿಟ್ ದಾಟಿದ್ದರಿಂದ ಪೂರ್ತಿ ಬಿಲ್ ಬರುತ್ತದೆ." if is_kn else "You crossed 200 units, so full slab charges apply."}</p>
        </div>
        """, unsafe_allow_html=True)
        voice_msg = (
            f"ಎಚ್ಚರಿಕೆ! ನಿಮ್ಮ ತಿಂಗಳ ಬಳಕೆ {monthly_units} ಯೂನಿಟ್ ಆಗಿದೆ. 200 ಯೂನಿಟ್ ದಾಟಿದ್ದರಿಂದ ನಿಮ್ಮ ಅಂದಾಜು ಬಿಲ್ {bill_amount} ರೂಪಾಯಿ ಬರುತ್ತದೆ."
            if is_kn else
            f"Warning! Your monthly usage is {monthly_units} units. Because you crossed 200 units, your estimated bill is {bill_amount} rupees."
        )

    if st.button("🔊 " + ("ಬಿಲ್ ಮಾಹಿತಿ ಕೇಳಿ (Listen)" if is_kn else "Listen to My Bill"), key="btn_tab1"):
        speak_text(voice_msg, voice_lang)

# ==========================================
# TAB 2: METER READING CALCULATOR
# ==========================================
with tab2:
    st.subheader("🔢 " + ("ಮೀಟರ್ ಸಂಖ್ಯೆ ಹಾಕಿ ಬಿಲ್ ನೋಡಿ" if is_kn else "Check Bill from Your Meter Box"))
    st.info("ನಿಮ್ಮ ಮನೆಯ ಹೊರಗಿರುವ ಮೀಟರ್ ಬಾಕ್ಸ್‌ನಲ್ಲಿ ಕಾಣುವ ಸಂಖ್ಯೆಯನ್ನು ಇಲ್ಲಿ ಹಾಕಿ." if is_kn else "Look at the digital number on your home meter box and enter it below.")

    prev_read = st.number_input("📄 " + ("ಹಿಂದಿನ ತಿಂಗಳ ರೀಡಿಂಗ್ (Old Reading)" if is_kn else "Old Reading (from last bill)"), min_value=0, value=1200)
    curr_read = st.number_input("📟 " + ("ಇಂದಿನ ಮೀಟರ್ ರೀಡಿಂಗ್ (Today's Reading)" if is_kn else "Today's Reading (on meter now)"), min_value=0, value=1365)

    if curr_read >= prev_read:
        used_units = curr_read - prev_read
        meter_bill, meter_free = estimate_bill(used_units)

        st.metric("ಒಟ್ಟು ಬಳಸಿದ ಯೂನಿಟ್ (Units Used)", f"{used_units} Units")
        if meter_free:
            rem = 200 - used_units
            st.success(f"🎉 {'ಸುರಕ್ಷಿತ! ಇನ್ನೂ' if is_kn else 'Safe! You still have'} {rem} {'ಯೂನಿಟ್ ಬಾಕಿ ಇದೆ (₹0 ಬಿಲ್).' if is_kn else 'free units left before any bill!'}")
            meter_msg = (
                f"ನೀವು ಇಲ್ಲಿಯವರೆಗೆ {used_units} ಯೂನಿಟ್ ಬಳಸಿದ್ದೀರಿ. ಇನ್ನೂ {rem} ಉಚಿತ ಯೂನಿಟ್ ಬಾಕಿ ಇದೆ."
                if is_kn else
                f"You have used {used_units} units so far. You still have {rem} free units left."
            )
        else:
            st.error(f"💸 {'ಅಂದಾಜು ಬಿಲ್:' if is_kn else 'Estimated Bill:'} ₹{meter_bill}")
            meter_msg = (
                f"ನೀವು {used_units} ಯೂನಿಟ್ ಬಳಸಿದ್ದೀರಿ. ನಿಮ್ಮ ಅಂದಾಜು ಬಿಲ್ {meter_bill} ರೂಪಾಯಿ."
                if is_kn else
                f"You have used {used_units} units. Your estimated bill is {meter_bill} rupees."
            )

        if st.button("🔊 " + ("ಮೀಟರ್ ಬಿಲ್ ಕೇಳಿ (Listen)" if is_kn else "Listen to Meter Result"), key="btn_tab2"):
            speak_text(meter_msg, voice_lang)
    else:
        st.warning("⚠️ " + ("ಇಂದಿನ ರೀಡಿಂಗ್ ಹಳೆಯ ರೀಡಿಂಗ್‌ಗಿಂತ ಹೆಚ್ಚಿರಬೇಕು." if is_kn else "Today's reading must be higher than the old reading."))

# ==========================================
# TAB 3: KID-FRIENDLY MONEY SAVING TIPS
# ==========================================
with tab3:
    st.subheader("💡 " + ("ಸುಲಭವಾಗಿ ಹಣ ಉಳಿಸುವ 3 ವಿಧಾನಗಳು" if is_kn else "3 Easy Ways to Save Money Today"))

    tip1 = st.checkbox("🚿 " + ("ಗೀಸರ್ (Water Heater) 10 ನಿಮಿಷ ಬೇಗ ಆಫ್ ಮಾಡಿ" if is_kn else "Turn off Water Heater 10 mins early"))
    tip2 = st.checkbox("🔌 " + ("ರಾತ್ರಿ ಟಿವಿ & ಚಾರ್ಜರ್ ಸ್ವಿಚ್ ಆಫ್ ಮಾಡಿ" if is_kn else "Switch off TV & chargers at the wall at night"))
    tip3 = st.checkbox("❄️ " + ("ಎಸಿ (AC) 24°C ನಲ್ಲಿ ಇಡಿ (16°C ಬದಲು)" if is_kn else "Keep AC at 24°C instead of 18°C"))

    saved_rupees = (tip1 * 180) + (tip2 * 90) + (tip3 * 450)

    if saved_rupees > 0:
        petrol_litres = round(saved_rupees / 102, 1)
        st.markdown(f"""
        <div class="green-box">
            <h3>🎉 {"ನೀವು ತಿಂಗಳಿಗೆ ಉಳಿಸುವ ಹಣ:" if is_kn else "You Save Every Month:"} ₹{saved_rupees}</h3>
            <p>{"ಇದು ವರ್ಷಕ್ಕೆ" if is_kn else "That is"} <b>₹{saved_rupees * 12}</b> {"ಮತ್ತು ಸುಮಾರು" if is_kn else "per year — equal to"} <b>{petrol_litres} L</b> {"ಪೆಟ್ರೋಲ್‌ಗೆ ಸಮ!" if is_kn else "of petrol!"}</p>
        </div>
        """, unsafe_allow_html=True)
        save_msg = (
            f"ಅಭಿನಂದನೆಗಳು! ಈ ಬದಲಾವಣೆಗಳಿಂದ ನೀವು ತಿಂಗಳಿಗೆ {saved_rupees} ರೂಪಾಯಿ ಉಳಿಸುತ್ತೀರಿ. ಇದು ವರ್ಷಕ್ಕೆ {saved_rupees * 12} ರೂಪಾಯಿ ಆಗುತ್ತದೆ."
            if is_kn else
            f"Awesome! With these habits, you save {saved_rupees} rupees every month, which is {saved_rupees * 12} rupees per year!"
        )
        if st.button("🔊 " + ("ಉಳಿತಾಯದ ಮಾಹಿತಿ ಕೇಳಿ (Listen)" if is_kn else "Listen to Savings"), key="btn_tab3"):
            speak_text(save_msg, voice_lang)
    else:
        st.write("👆 " + ("ಮೇಲಿನ ಬಾಕ್ಸ್‌ಗಳನ್ನು ಟಿಕ್ ಮಾಡಿ ಎಷ್ಟು ಹಣ ಉಳಿಯುತ್ತದೆ ನೋಡಿ!" if is_kn else "Tick the boxes above to see how much money you save!"))
        
