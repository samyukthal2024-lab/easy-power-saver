import streamlit as st
from gtts import gTTS
import io

st.set_page_config(page_title="Simple Power Saver", page_icon="⚡", layout="centered")

st.markdown("""
<style>
    .big-font { font-size: 22px !important; font-weight: bold; }
    .green-box { background-color: #d4edda; color: #155724; padding: 18px; border-radius: 12px; border-left: 8px solid #28a745; margin: 10px 0; }
    .red-box { background-color: #f8d7da; color: #721c24; padding: 18px; border-radius: 12px; border-left: 8px solid #dc3545; margin: 10px 0; }
    .tip-box { background-color: #fff3cd; color: #856404; padding: 16px; border-radius: 12px; border-left: 8px solid #ffc107; margin: 10px 0; }
</style>
""", unsafe_allow_html=True)

TEXT = {
    "English": {
        "code": "en", "title": "⚡ Easy Home Power & Money Saver",
        "sub": "No watts, no math—just tap what you use at home!",
        "tabs": ["🏠 1. Home Bill", "🔢 2. Meter Box", "💰 3. Save Money"],
        "tap_items": "Tap + or - for items in your house:",
        "items": ["🌀 Fans", "💡 Lights", "📺 TV", "🧊 Fridge", "🚿 Water Heater", "❄️ AC"],
        "usage_q": "⏰ How much do you use them daily?",
        "usage_opts": ["Little", "Normal", "Heavy"],
        "free_title": "✅ GREAT NEWS! Likely ₹0 Bill",
        "free_desc": "You are safely under the 200-unit free limit!",
        "high_title": "⚠️ HIGH USAGE! Estimated Bill:",
        "high_desc": "You crossed 200 units, so full slab charges apply.",
        "units_lbl": "Units / Month",
        "auto_head": "🔍 Biggest Power User in Your Home:",
        "no_items": "Add at least 1 appliance above to see your biggest power user.",
        "listen_btn": "🔊 Listen to My Bill & Advice",
        "meter_head": "🔢 Check Bill from Your Meter Box",
        "meter_info": "Look at the digital number on your home meter box and enter it below.",
        "old_read": "📄 Old Reading (from last bill)",
        "new_read": "📟 Today's Reading (on meter now)",
        "used_lbl": "Units Used So Far",
        "meter_safe": "🎉 Safe! Free units remaining:",
        "meter_err": "⚠️ Today's reading must be higher than old reading.",
        "listen_meter": "🔊 Listen to Meter Result",
        "save_head": "💡 3 Easy Habits to Save Money Today",
        "tips": [
            "🚿 Turn off Water Heater 10 mins early (Saves ₹180/mo)",
            "🔌 Switch off TV & chargers at night (Saves ₹90/mo)",
            "❄️ Keep AC at 24°C instead of 18°C (Saves ₹450/mo)"
        ],
        "save_win": "🎉 You Save Every Month:",
        "save_tick": "👆 Tick the boxes above to see how much money you save!",
        "listen_save": "🔊 Listen to My Savings"
    },
    "ಕನ್ನಡ (Kannada)": {
        "code": "kn", "title": "⚡ ಸುಲಭ ವಿದ್ಯುತ್ ಬಿಲ್ & ಉಳಿತಾಯ",
        "sub": "ಕರೆಂಟ್ ಬಗ್ಗೆ ಏನೂ ತಿಳಿಯದಿದ್ದರೂ ಸುಲಭವಾಗಿ ಬಳಸಿ!",
        "tabs": ["🏠 1. ಮನೆ ಬಿಲ್", "🔢 2. ಮೀಟರ್ ರೀಡಿಂಗ್", "💰 3. ಹಣ ಉಳಿಸಿ"],
        "tap_items": "ನಿಮ್ಮ ಮನೆಯಲ್ಲಿ ಎಷ್ಟು ವಸ್ತುಗಳಿವೆ?",
        "items": ["🌀 ಫ್ಯಾನ್ (Fans)", "💡 ಲೈಟ್ (Lights)", "📺 ಟಿವಿ (TV)", "🧊 ಫ್ರಿಡ್ಜ್ (Fridge)", "🚿 ಗೀಸರ್ (Heater)", "❄️ ಎಸಿ (AC)"],
        "usage_q": "⏰ ದಿನಕ್ಕೆ ಎಷ್ಟು ಹೊತ್ತು ಬಳಸುತ್ತೀರಿ?",
        "usage_opts": ["ಕಡಿಮೆ (Little)", "ಸಾಧಾರಣ (Normal)", "ಹೆಚ್ಚು (Heavy)"],
        "free_title": "✅ ಶುಭ ಸುದ್ದಿ! ನಿಮ್ಮ ಬಿಲ್ ₹0 ಆಗಿರಬಹುದು",
        "free_desc": "ನೀವು 200 ಯೂನಿಟ್ ಉಚಿತ ಮಿತಿಯ ಒಳಗಿದ್ದೀರಿ!",
        "high_title": "⚠️ ಎಚ್ಚರಿಕೆ! ಅಂದಾಜು ಬಿಲ್:",
        "high_desc": "200 ಯೂನಿಟ್ ದಾಟಿದ್ದರಿಂದ ಪೂರ್ತಿ ಬಿಲ್ ಬರುತ್ತದೆ.",
        "units_lbl": "ಯೂನಿಟ್ / ತಿಂಗಳಿಗೆ",
        "auto_head": "🔍 ನಿಮ್ಮ ಮನೆಯಲ್ಲಿ ಹೆಚ್ಚು ಕರೆಂಟ್ ಬಳಸುವ ವಸ್ತು:",
        "no_items": "ಯಾವುದಾದರೂ ಒಂದು ವಸ್ತುವನ್ನು ಆಯ್ಕೆಮಾಡಿ.",
        "listen_btn": "🔊 ಬಿಲ್ ಮತ್ತು ಸಲಹೆ ಕೇಳಿ (Voice)",
        "meter_head": "🔢 ಮೀಟರ್ ಸಂಖ್ಯೆ ಹಾಕಿ ಬಿಲ್ ನೋಡಿ",
        "meter_info": "ನಿಮ್ಮ ಮನೆಯ ಮೀಟರ್ ಬಾಕ್ಸ್‌ನಲ್ಲಿ ಕಾಣುವ ಸಂಖ್ಯೆಯನ್ನು ಇಲ್ಲಿ ಹಾಕಿ.",
        "old_read": "📄 ಹಿಂದಿನ ತಿಂಗಳ ರೀಡಿಂಗ್",
        "new_read": "📟 ಇಂದಿನ ಮೀಟರ್ ರೀಡಿಂಗ್",
        "used_lbl": "ಇಲ್ಲಿಯವರೆಗೆ ಬಳಸಿದ ಯೂನಿಟ್",
        "meter_safe": "🎉 ಸುರಕ್ಷಿತ! ಉಳಿದಿರುವ ಉಚಿತ ಯೂನಿಟ್:",
        "meter_err": "⚠️ ಇಂದಿನ ರೀಡಿಂಗ್ ಹಳೆಯ ರೀಡಿಂಗ್‌ಗಿಂತ ಹೆಚ್ಚಿರಬೇಕು.",
        "listen_meter": "🔊 ಮೀಟರ್ ಮಾಹಿತಿ ಕೇಳಿ (Voice)",
        "save_head": "💡 ಸುಲಭವಾಗಿ ಹಣ ಉಳಿಸುವ 3 ವಿಧಾನಗಳು",
        "tips": [
            "🚿 ಗೀಸರ್ 10 ನಿಮಿಷ ಬೇಗ ಆಫ್ ಮಾಡಿ (ತಿಂಗಳಿಗೆ ₹180 ಉಳಿತಾಯ)",
            "🔌 ರಾತ್ರಿ ಟಿವಿ & ಚಾರ್ಜರ್ ಸ್ವಿಚ್ ಆಫ್ ಮಾಡಿ (₹90 ಉಳಿತಾಯ)",
            "❄️ ಎಸಿ 24°C ನಲ್ಲಿ ಇಡಿ (ತಿಂಗಳಿಗೆ ₹450 ಉಳಿತಾಯ)"
        ],
        "save_win": "🎉 ನೀವು ತಿಂಗಳಿಗೆ ಉಳಿಸುವ ಹಣ:",
        "save_tick": "👆 ಮೇಲಿನ ಬಾಕ್ಸ್‌ಗಳನ್ನು ಟಿಕ್ ಮಾಡಿ ಎಷ್ಟು ಹಣ ಉಳಿಯುತ್ತದೆ ನೋಡಿ!",
        "listen_save": "🔊 ಉಳಿತಾಯದ ಮಾಹಿತಿ ಕೇಳಿ (Voice)"
    },
    "हिंदी (Hindi)": {
        "code": "hi", "title": "⚡ आसान बिजली बिल और बचत ऐप",
        "sub": "बिजली की तकनीकी जानकारी के बिना अपना बिल जानें!",
        "tabs": ["🏠 1. घर का बिल", "🔢 2. मीटर रीडिंग", "💰 3. पैसे बचाएं"],
        "tap_items": "आपके घर में कितने उपकरण हैं?",
        "items": ["🌀 पंखा (Fans)", "💡 लाइट (Lights)", "📺 टीवी (TV)", "🧊 फ्रिज (Fridge)", "🚿 गीजर (Heater)", "❄️ एसी (AC)"],
        "usage_q": "⏰ रोज़ाना कितना इस्तेमाल होता है?",
        "usage_opts": ["कम (Little)", "सामान्य (Normal)", "ज़्यादा (Heavy)"],
        "free_title": "✅ खुशखबरी! आपका बिल ₹0 हो सकता है",
        "free_desc": "आप 200 यूनिट की मुफ्त सीमा के अंदर हैं!",
        "high_title": "⚠️ सावधान! अनुमानित बिल:",
        "high_desc": "200 यूनिट से ज़्यादा होने पर पूरा बिल लगेगा।",
        "units_lbl": "यूनिट / महीना",
        "auto_head": "🔍 आपके घर में सबसे ज़्यादा बिजली खाने वाला उपकरण:",
        "no_items": "ऊपर कम से कम 1 उपकरण चुनें।",
        "listen_btn": "🔊 बिल और सलाह सुनें (Voice)",
        "meter_head": "🔢 मीटर नंबर डालकर बिल देखें",
        "meter_info": "अपने घर के मीटर बॉक्स पर दिख रहा नंबर नीचे डालें।",
        "old_read": "📄 पिछली रीडिंग (Old Reading)",
        "new_read": "📟 आज की रीडिंग (Today's Reading)",
        "used_lbl": "अब तक खर्च हुई यूनिट",
        "meter_safe": "🎉 सुरक्षित! बची हुई मुफ्त यूनिट:",
        "meter_err": "⚠️ आज की रीडिंग पुरानी रीडिंग से ज़्यादा होनी चाहिए।",
        "listen_meter": "🔊 मीटर का नतीजा सुनें (Voice)",
        "save_head": "💡 पैसे बचाने के 3 आसान तरीके",
        "tips": [
            "🚿 गीजर 10 मिनट पहले बंद करें (₹180/महीना बचत)",
            "🔌 रात को टीवी और चार्जर का स्विच बंद करें (₹90/महीना बचत)",
            "❄️ एसी को 24°C पर चलाएं (₹450/महीना बचत)"
        ],
        "save_win": "🎉 आपकी हर महीने की बचत:",
        "save_tick": "👆 ऊपर दिए बॉक्स पर टिक करें और अपनी बचत देखें!",
        "listen_save": "🔊 अपनी बचत सुनें (Voice)"
    }
}
TEXT["தமிழ் (Tamil)"] = {
    "code": "ta", "title": "⚡ எளிய மின்சார பில் & சேமிப்பு",
    "sub": "மின்சார கணக்கு தெரியாமலேயே எளிதாகப் பயன்படுத்துங்கள்!",
    "tabs": ["🏠 1. வீட்டு பில்", "🔢 2. மீட்டர் ரீடிங்", "💰 3. பணம் சேமிக்க"],
    "tap_items": "உங்கள் வீட்டில் எத்தனை பொருட்கள் உள்ளன?",
    "items": ["🌀 ஃபேன் (Fans)", "💡 லைட் (Lights)", "📺 டிவி (TV)", "🧊 ஃபிரிட்ஜ் (Fridge)", "🚿 கீசர் (Heater)", "❄️ ஏசி (AC)"],
    "usage_q": "⏰ தினமும் எவ்வளவு நேரம் பயன்படுத்துவீர்கள்?",
    "usage_opts": ["குறைவு (Little)", "சாதாரணம் (Normal)", "அதிகம் (Heavy)"],
    "free_title": "✅ நல்ல செய்தி! உங்கள் பில் ₹0 ஆக இருக்கலாம்",
    "free_desc": "நீங்கள் 200 யூனிட் இலவச வரம்பிற்குள் இருக்கிறீர்கள்!",
    "high_title": "⚠️ கவனம்! உத்தேச பில்:",
    "high_desc": "200 யூனிட்டைத் தாண்டியதால் முழு கட்டணம் பொருந்தும்.",
    "units_lbl": "யூனிட் / மாதம்",
    "auto_head": "🔍 உங்கள் வீட்டில் அதிக மின்சாரம் எடுக்கும் பொருள்:",
    "no_items": "மேலே குறைந்தது 1 பொருளைத் தேர்ந்தெடுக்கவும்.",
    "listen_btn": "🔊 பில் மற்றும் ஆலோசனையைக் கேளுங்கள்",
    "meter_head": "🔢 மீட்டர் எண் மூலம் பில் பார்க்கவும்",
    "meter_info": "உங்கள் வீட்டு மீட்டர் பெட்டியில் உள்ள எண்ணை கீழே உள்ளிடவும்.",
    "old_read": "📄 பழைய ரீடிங் (Old Reading)",
    "new_read": "📟 இன்றைய ரீடிங் (Today's Reading)",
    "used_lbl": "இதுவரை பயன்படுத்திய யூனிட்",
    "meter_safe": "🎉 பாதுகாப்பு! மீதமுள்ள இலவச யூனிட்:",
    "meter_err": "⚠️ இன்றைய ரீடிங் பழைய ரீடிங்கை விட அதிகமாக இருக்க வேண்டும்.",
    "listen_meter": "🔊 மீட்டர் தகவலைக் கேளுங்கள்",
    "save_head": "💡 பணத்தைச் சேமிக்க 3 எளிய வழிகள்",
    "tips": [
        "🚿 கீசரை 10 நிமிடம் முன்னதாக அணைக்கவும் (மாதம் ₹180 சேமிப்பு)",
        "🔌 இரவில் டிவி & சார்ஜர் சுவிட்சை அணைக்கவும் (₹90 சேமிப்பு)",
        "❄️ ஏசியை 24°C-ல் வைக்கவும் (மாதம் ₹450 சேமிப்பு)"
    ],
    "save_win": "🎉 நீங்கள் ஒவ்வொரு மாதமும் சேமிக்கும் பணம்:",
    "save_tick": "👆 எவ்வளவு பணம் சேமிக்கலாம் எனப் பார்க்க மேலே டிக் செய்யவும்!",
    "listen_save": "🔊 சேமிப்புத் தகவலைக் கேளுங்கள்"
}

TEXT["తెలుగు (Telugu)"] = {
    "code": "te", "title": "⚡ సులభమైన కరెంట్ బిల్ & పొదుపు",
    "sub": "కరెంట్ గురించి ఏమీ తెలియకపోయినా సులభంగా వాడండి!",
    "tabs": ["🏠 1. ఇంటి బిల్లు", "🔢 2. మీటర్ రీడింగ్", "💰 3. డబ్బు ఆదా"],
    "tap_items": "మీ ఇంట్లో ఎన్ని వస్తువులు ఉన్నాయి?",
    "items": ["🌀 ఫ్యాన్ (Fans)", "💡 లైట్లు (Lights)", "📺 టీవీ (TV)", "🧊 ఫ్రిడ్జ్ (Fridge)", "🚿 గీజర్ (Heater)", "❄️ ఏసీ (AC)"],
    "usage_q": "⏰ రోజుకు ఎంత సేపు వాడతారు?",
    "usage_opts": ["తక్కువ (Little)", "సాధారణం (Normal)", "ఎక్కువ (Heavy)"],
    "free_title": "✅ శుభవార్త! మీ బిల్లు ₹0 కావచ్చు",
    "free_desc": "మీరు 200 యూనిట్ల ఉచిత పరిమితిలో ఉన్నారు!",
    "high_title": "⚠️ హెచ్చరిక! అంచనా బిల్లు:",
    "high_desc": "200 యూనిట్లు దాటినందున పూర్తి బిల్లు వస్తుంది.",
    "units_lbl": "యూనిట్లు / నెలకు",
    "auto_head": "🔍 మీ ఇంట్లో ఎక్కువ కరెంట్ వాడే వస్తువు:",
    "no_items": "పైన కనీసం 1 వస్తువును ఎంచుకోండి.",
    "listen_btn": "🔊 బిల్లు మరియు సలహా వినండి (Voice)",
    "meter_head": "🔢 మీటర్ నంబర్ వేసి బిల్లు చూడండి",
    "meter_info": "మీ ఇంటి మీటర్ బాక్స్‌పై కనిపించే నంబర్‌ను కింద వేయండి.",
    "old_read": "📄 పాత రీడింగ్ (Old Reading)",
    "new_read": "📟 నేటి రీడింగ్ (Today's Reading)",
    "used_lbl": "ఇప్పటివరకు వాడిన యూనిట్లు",
    "meter_safe": "🎉 సురక్షితం! మిగిలిన ఉచిత యూనిట్లు:",
    "meter_err": "⚠️ నేటి రీడింగ్ పాత రీడింగ్ కంటే ఎక్కువగా ఉండాలి.",
    "listen_meter": "🔊 మీటర్ వివరాలు వినండి (Voice)",
    "save_head": "💡 డబ్బు ఆదా చేసే 3 సులభమైన మార్గాలు",
    "tips": [
        "🚿 గీజర్ 10 నిమిషాలు ముందుగా ఆపండి (నెలకు ₹180 ఆదా)",
        "🔌 రాత్రి టీవీ & ఛార్జర్ స్విచ్ ఆఫ్ చేయండి (₹90 ఆదా)",
        "❄️ ఏసీని 24°C వద్ద ఉంచండి (నెలకు ₹450 ఆదా)"
    ],
    "save_win": "🎉 మీరు ప్రతి నెలా ఆదా చేసే డబ్బు:",
    "save_tick": "👆 ఎంత డబ్బు ఆదా అవుతుందో చూడటానికి పైన టిక్ చేయండి!",
    "listen_save": "🔊 పొదుపు వివరాలు వినండి (Voice)"
}

def speak_text(text, lang_code):
    try:
        tts = gTTS(text=text, lang=lang_code, slow=False)
        audio_bytes = io.BytesIO()
        tts.write_to_fp(audio_bytes)
        audio_bytes.seek(0)
        st.audio(audio_bytes, format="audio/mp3")
    except Exception:
        st.warning("Voice audio could not load right now. Please check internet connection.")

use_translator = st.toggle("🌐 Translate Language / ಭಾಷೆ ಬದಲಿಸಿ / भाषा बदलें", value=False)
if use_translator:
    lang = st.selectbox("Choose your language:", ["ಕನ್ನಡ (Kannada)", "हिंदी (Hindi)", "தமிழ் (Tamil)", "తెలుగు (Telugu)"])
else:
    lang = "English"

T = TEXT[lang]
v_code = T["code"]

st.title(T["title"])
st.write(T["sub"])

def estimate_bill(units):
    if units <= 200:
        return 0, True
    bill = (100 * 4.75) + (100 * 6.50) + ((units - 200) * 8.20)
    return round(bill), False

tab1, tab2, tab3 = st.tabs(T["tabs"])

with tab1:
    st.subheader(T["tap_items"])
    col1, col2 = st.columns(2)
    with col1:
        fans = st.number_input(T["items"][0], 0, 15, 2)
        lights = st.number_input(T["items"][1], 0, 25, 4)
        tv = st.number_input(T["items"][2], 0, 5, 1)
    with col2:
        fridge = st.number_input(T["items"][3], 0, 3, 1)
        geyser = st.number_input(T["items"][4], 0, 4, 1)
        ac = st.number_input(T["items"][5], 0, 5, 0)

    usage_idx = st.select_slider(T["usage_q"], options=[0, 1, 2], value=1, format_func=lambda x: T["usage_opts"][x])
    multiplier = [0.7, 1.0, 1.4][usage_idx]

    breakdown = {
        T["items"][0]: round(fans * 18 * multiplier),
        T["items"][1]: round(lights * 5 * multiplier),
        T["items"][2]: round(tv * 15 * multiplier),
        T["items"][3]: round(fridge * 45 * multiplier),
        T["items"][4]: round(geyser * 45 * multiplier),
        T["items"][5]: round(ac * 120 * multiplier),
    }

    monthly_units = sum(breakdown.values())
    bill_amount, is_free = estimate_bill(monthly_units)
    top_item = max(breakdown, key=breakdown.get)
    top_units = breakdown[top_item]
    cut_units = round(top_units * 0.30)
    cut_rupees = round(cut_units * 7.5)

    st.divider()
    if is_free:
        st.markdown(f'<div class="green-box"><h3>{T["free_title"]}</h3><p class="big-font">{monthly_units} {T["units_lbl"]}</p><p>{T["free_desc"]}</p></div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="red-box"><h3>{T["high_title"]} ₹{bill_amount}</h3><p class="big-font">{monthly_units} {T["units_lbl"]}</p><p>{T["high_desc"]}</p></div>', unsafe_allow_html=True)

    if top_units > 0:
        advice_line = {
            "en": f"Your {top_item} uses the most power ({top_units} units/month). Reducing its daily time by 30% saves ~{cut_units} units (₹{cut_rupees}/month)!",
            "kn": f"ನಿಮ್ಮ ಮನೆಯಲ್ಲಿ {top_item} ಅತಿ ಹೆಚ್ಚು ({top_units} ಯೂನಿಟ್) ಕರೆಂಟ್ ಬಳಸುತ್ತಿದೆ. ಇದರ ಬಳಕೆಯನ್ನು ಸ್ವಲ್ಪ ಕಡಿಮೆ ಮಾಡಿದರೆ ತಿಂಗಳಿಗೆ ~{cut_units} ಯೂನಿಟ್ (₹{cut_rupees}) ಉಳಿಸಬಹುದು!",
            "hi": f"आपके घर में {top_item} सबसे ज़्यादा ({top_units} यूनिट) बिजली ले रहा है। इसका समय थोड़ा कम करने से हर महीने ~{cut_units} यूनिट (₹{cut_rupees}) बचेंगे!",
            "ta": f"உங்கள் வீட்டில் {top_item} அதிக மின்சாரம் ({top_units} யூனிட்) எடுக்கிறது. இதன் நேரத்தைக் குறைத்தால் மாதம் ~{cut_units} யூனிட் (₹{cut_rupees}) சேமிக்கலாம்!",
            "te": f"మీ ఇంట్లో {top_item} అత్యధికంగా ({top_units} యూనిట్లు) కరెంట్ వాడుతోంది. దీని వాడకం తగ్గిస్తే నెలకు ~{cut_units} యూనిట్లు (₹{cut_rupees}) ఆదా అవుతాయి!"
        }[v_code]

        st.markdown(f'<div class="tip-box"><b>{T["auto_head"]}</b><br>{advice_line}</div>', unsafe_allow_html=True)

        voice_msg = {
            "en": f"Your estimated usage is {monthly_units} units and your estimated bill is {bill_amount} rupees. {advice_line}",
            "kn": f"ನಿಮ್ಮ ತಿಂಗಳ ಬಳಕೆ {monthly_units} ಯೂನಿಟ್ ಮತ್ತು ಅಂದಾಜು ಬಿಲ್ {bill_amount} ರೂಪಾಯಿ. {advice_line}",
            "hi": f"आपकी मासिक खपत {monthly_units} यूनिट है और अनुमानित बिल {bill_amount} रुपये है। {advice_line}",
            "ta": f"உங்கள் மாதாந்திர பயன்பாடு {monthly_units} யூனிட் மற்றும் உத்தேச பில் {bill_amount} ரூபாய். {advice_line}",
            "te": f"మీ నెలవారీ వాడకం {monthly_units} యూనిట్లు మరియు అంచనా బిల్లు {bill_amount} రూపాయలు. {advice_line}"
        }[v_code]

        if st.button(T["listen_btn"], key="btn_t1"):
            speak_text(voice_msg, v_code)
    else:
        st.info(T["no_items"])

with tab2:
    st.subheader(T["meter_head"])
    st.info(T["meter_info"])
    prev_read = st.number_input(T["old_read"], min_value=0, value=1200)
    curr_read = st.number_input(T["new_read"], min_value=0, value=1365)

    if curr_read >= prev_read:
        used_units = curr_read - prev_read
        meter_bill, meter_free = estimate_bill(used_units)
        st.metric(T["used_lbl"], f"{used_units} Units")
        if meter_free:
            rem = 200 - used_units
            st.success(f"{T['meter_safe']} {rem} Units (₹0 Bill)")
            m_voice = {
                "en": f"You used {used_units} units. You still have {rem} free units left.",
                "kn": f"ನೀವು {used_units} ಯೂನಿಟ್ ಬಳಸಿದ್ದೀರಿ. ಇನ್ನೂ {rem} ಉಚಿತ ಯೂನಿಟ್ ಬಾಕಿ ಇದೆ.",
                "hi": f"आपने {used_units} यूनिट इस्तेमाल किए हैं। अभी {rem} मुफ्त यूनिट बाकी हैं।",
                "ta": f"நீங்கள் {used_units} யூனிட் பயன்படுத்தியுள்ளீர்கள். இன்னும் {rem} இலவச யூனிட் உள்ளது.",
                "te": f"మీరు {used_units} యూనిట్లు వాడారు. ఇంకా {rem} ఉచిత యూనిట్లు మిగిలి ఉన్నాయి."
            }[v_code]
        else:
            st.error(f"💸 {T['high_title']} ₹{meter_bill}")
                        m_voice = {
                "en": f"You used {used_units} units. Your estimated bill is {meter_bill} rupees.",
                "kn": f"ನೀವು {used_units} ಯೂನಿಟ್ ಬಳಸಿದ್ದೀರಿ. ನಿಮ್ಮ ಅಂದಾಜು ಬಿಲ್ {meter_bill} ರೂಪಾಯಿ.",
                "hi": f"आपने {used_units} यूनिट इस्तेमाल किए हैं। आपका अनुमानित बिल {meter_bill} रुपये है।",
                "ta": f"நீங்கள் {used_units} யூனிட் பயன்படுத்தியுள்ளீர்கள். உங்கள் உத்தேச பில் {meter_bill} ரூபாய்.",
                "te": f"మీరు {used_units} యూనిట్లు వాడారు. మీ అంచనా బిల్లు {meter_bill} రూపాయలు."
            }[v_code]

        if st.button(T["listen_meter"], key="btn_t2"):
            speak_text(m_voice, v_code)
    else:
        st.warning(T["meter_err"])

with tab3:
    st.subheader(T["save_head"])
    tip1 = st.checkbox(T["tips"][0])
    tip2 = st.checkbox(T["tips"][1])
    tip3 = st.checkbox(T["tips"][2])
    saved_rupees = (tip1 * 180) + (tip2 * 90) + (tip3 * 450)

    if saved_rupees > 0:
        petrol_litres = round(saved_rupees / 102, 1)
        st.markdown(f'<div class="green-box"><h3>{T["save_win"]} ₹{saved_rupees}</h3><p class="big-font">₹{saved_rupees * 12} / Year (~{petrol_litres} L Petrol)</p></div>', unsafe_allow_html=True)
        s_voice = {
            "en": f"You save {saved_rupees} rupees every month, which is {saved_rupees * 12} rupees per year.",
            "kn": f"ನೀವು ತಿಂಗಳಿಗೆ {saved_rupees} ರೂಪಾಯಿ ಉಳಿಸುತ್ತೀರಿ. ಇದು ವರ್ಷಕ್ಕೆ {saved_rupees * 12} ರೂಪಾಯಿ ಆಗುತ್ತದೆ.",
            "hi": f"आप हर महीने {saved_rupees} रुपये बचाते हैं, जो साल के {saved_rupees * 12} रुपये होते हैं।",
            "ta": f"நீங்கள் மாதம் {saved_rupees} ரூபாய் சேமிக்கிறீர்கள். இது வருடத்திற்கு {saved_rupees * 12} ரூபாய்.",
            "te": f"మీరు నెలకు {saved_rupees} రూపాయలు ఆదా చేస్తారు. ఇది సంవత్సరానికి {saved_rupees * 12} రూపాయలు."
        }[v_code]

        if st.button(T["listen_save"], key="btn_t3"):
            speak_text(s_voice, v_code)
    else:
        st.write(T["save_tick"])
        
