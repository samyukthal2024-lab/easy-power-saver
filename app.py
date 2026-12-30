import streamlit as st
from gtts import gTTS
import io

st.set_page_config(page_title="Simple Power Saver", page_icon="⚡", layout="centered")

st.markdown("""
<style>
    .big-font { font-size: 22px !important; font-weight: bold; }
    .green-box {
        background-color: #d4edda; color: #155724; padding: 18px;
        border-radius: 12px; border-left: 8px solid #28a745; margin: 10px 0;
    }
    .red-box {
        background-color: #f8d7da; color: #721c24; padding: 18px;
        border-radius: 12px; border-left: 8px solid #dc3545; margin: 10px 0;
    }
    .tip-box {
        background-color: #fff3cd; color: #856404; padding: 16px;
        border-radius: 12px; border-left: 8px solid #ffc107; margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# --- 5-LANGUAGE DICTIONARY ---
TEXT = {
    "English": {
        "code": "en",
        "title": "⚡ Easy Home Power & Money Saver",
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
        "code": "kn",
        "title": "⚡ ಸುಲಭ ವಿದ್ಯುತ್ ಬಿಲ್ & ಉಳಿತಾಯ",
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
        "code": "hi",
        "title": "⚡ आसान बिजली बिल और बचत ऐप",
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
    },
    "தமிழ் (Tamil)": {
        "code": "ta",
        "title": "⚡ எளிய மின்சார பில் & சேமிப்பு",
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
    },
    "తెలుగు (Telugu)": {
        "code": "te",
        "title": "⚡ సులభమైన కరెంట్ బిల్ & పొదుపు",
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
        
