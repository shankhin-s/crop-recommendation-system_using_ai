"""
Explainable AI-Based Crop Recommendation System
-----------------------------------------------
Simple Flask app using beginner-friendly rule-based logic.
"""

from io import BytesIO

from flask import Flask, render_template, request, send_file

app = Flask(__name__)

WEBSITE_URL = "https://agrixplain-ai.example.com"


# Reusable crop metadata shown on the result page.
CROP_DETAILS = {
    "Rice": {
        "image": "images/rice.svg",
        "water": "High",
        "fertilizer": "Nitrogen-rich fertilizer",
        "climate": "Warm and humid",
        "soil_match": ["Clay Soil", "Black Soil"],
    },
    "Wheat": {
        "image": "images/wheat.svg",
        "water": "Moderate",
        "fertilizer": "Balanced NPK fertilizer",
        "climate": "Cool to moderate",
        "soil_match": ["Black Soil", "Red Soil"],
    },
    "Maize": {
        "image": "images/maize.svg",
        "water": "Moderate",
        "fertilizer": "Phosphorus and nitrogen mix",
        "climate": "Warm with moderate rainfall",
        "soil_match": ["Red Soil", "Sandy Soil"],
    },
    "Cotton": {
        "image": "images/cotton.svg",
        "water": "Moderate",
        "fertilizer": "Potash and organic compost",
        "climate": "Warm and dry",
        "soil_match": ["Black Soil", "Red Soil"],
    },
    "Sugarcane": {
        "image": "images/sugarcane.svg",
        "water": "High",
        "fertilizer": "Nitrogen and potassium rich",
        "climate": "Hot and humid",
        "soil_match": ["Clay Soil", "Black Soil"],
    },
    "Millets": {
        "image": "images/millet.svg",
        "water": "Low",
        "fertilizer": "Low-input bio-fertilizer",
        "climate": "Dry and semi-arid",
        "soil_match": ["Sandy Soil", "Red Soil"],
    },
    "Groundnut": {
        "image": "images/groundnut.svg",
        "water": "Low to moderate",
        "fertilizer": "Calcium and organic compost",
        "climate": "Warm and moderately dry",
        "soil_match": ["Sandy Soil", "Red Soil"],
    },
    "Ragi": {
        "image": "images/ragi.svg",
        "water": "Low to moderate",
        "fertilizer": "Farmyard manure and NPK",
        "climate": "Mild and less humid",
        "soil_match": ["Red Soil", "Sandy Soil"],
    },
}

# Simple language dictionaries for beginner-friendly multilingual support.
LANGUAGE_LABELS = {
    "en": {
        "nav_home": "Home",
        "nav_analysis": "Start Analysis",
        "nav_about": "About",
    },
    "hi": {
        "nav_home": "होम",
        "nav_analysis": "विश्लेषण शुरू करें",
        "nav_about": "परियोजना के बारे में",
    },
    "kn": {
        "nav_home": "ಮುಖಪುಟ",
        "nav_analysis": "ವಿಶ್ಲೇಷಣೆ ಪ್ರಾರಂಭಿಸಿ",
        "nav_about": "ಪ್ರಾಜೆಕ್ಟ್ ಬಗ್ಗೆ",
    },
}

CROP_NAME_TRANSLATIONS = {
    "Rice": {"en": "Rice", "hi": "धान", "kn": "ಅಕ್ಕಿ"},
    "Wheat": {"en": "Wheat", "hi": "गेहूं", "kn": "ಗೋಧಿ"},
    "Maize": {"en": "Maize", "hi": "मक्का", "kn": "ಮೆಕ್ಕೆಜೋಳ"},
    "Cotton": {"en": "Cotton", "hi": "कपास", "kn": "ಹತ್ತಿ"},
    "Sugarcane": {"en": "Sugarcane", "hi": "गन्ना", "kn": "ಕಬ್ಬು"},
    "Millets": {"en": "Millets", "hi": "बाजरा/मिलेट्स", "kn": "ಸಜ್ಜೆ/ಮಿಲ್ಲೆಟ್ಸ್"},
    "Groundnut": {"en": "Groundnut", "hi": "मूंगफली", "kn": "ಕಡಲೆಕಾಯಿ"},
    "Ragi": {"en": "Ragi", "hi": "रागी", "kn": "ರಾಗಿ"},
}

SOIL_TYPE_TRANSLATIONS = {
    "Black Soil": {"en": "Black Soil", "hi": "काली मिट्टी", "kn": "ಕರಿ ಮಣ್ಣು"},
    "Red Soil": {"en": "Red Soil", "hi": "लाल मिट्टी", "kn": "ಕೆಂಪು ಮಣ್ಣು"},
    "Sandy Soil": {"en": "Sandy Soil", "hi": "बलुई मिट्टी", "kn": "ಮರಳು ಮಣ್ಣು"},
    "Clay Soil": {"en": "Clay Soil", "hi": "चिकनी मिट्टी", "kn": "ಜೇಡಿಮಣ್ಣು"},
}

SEASON_TRANSLATIONS = {
    "Summer": {"en": "Summer", "hi": "गर्मी", "kn": "ಬೇಸಿಗೆ"},
    "Winter": {"en": "Winter", "hi": "सर्दी", "kn": "ಚಳಿಗಾಲ"},
    "Monsoon": {"en": "Monsoon", "hi": "मानसून", "kn": "ಮಳೆಗಾಲ"},
}

CLIMATE_TRANSLATIONS = {
    "Warm and humid": {"en": "Warm and humid", "hi": "गर्म और आर्द्र", "kn": "ಬೆಚ್ಚಗಿನ ಮತ್ತು ತೇವಾಂಶ ಹೆಚ್ಚು"},
    "Cool to moderate": {"en": "Cool to moderate", "hi": "ठंडा से मध्यम", "kn": "ತಂಪುದಿಂದ ಮಧ್ಯಮ"},
    "Warm with moderate rainfall": {
        "en": "Warm with moderate rainfall",
        "hi": "मध्यम वर्षा के साथ गर्म",
        "kn": "ಮಧ್ಯಮ ಮಳೆಯೊಂದಿಗೆ ಬೆಚ್ಚಗಿನ",
    },
    "Warm and dry": {"en": "Warm and dry", "hi": "गर्म और शुष्क", "kn": "ಬೆಚ್ಚಗಿನ ಮತ್ತು ಒಣ"},
    "Hot and humid": {"en": "Hot and humid", "hi": "गर्म और आर्द्र", "kn": "ಬಿಸಿ ಮತ್ತು ತೇವಾಂಶ ಹೆಚ್ಚು"},
    "Dry and semi-arid": {"en": "Dry and semi-arid", "hi": "शुष्क और अर्ध-शुष्क", "kn": "ಒಣ ಮತ್ತು ಅರ್ಧ-ಒಣ"},
    "Warm and moderately dry": {
        "en": "Warm and moderately dry",
        "hi": "गर्म और मध्यम शुष्क",
        "kn": "ಬೆಚ್ಚಗಿನ ಮತ್ತು ಮಧ್ಯಮ ಒಣ",
    },
    "Mild and less humid": {"en": "Mild and less humid", "hi": "हल्का और कम आर्द्र", "kn": "ಮಂದ ಮತ್ತು ಕಡಿಮೆ ತೇವಾಂಶ"},
}

METRIC_LABEL_TRANSLATIONS = {
    "Soil Suitability": {"en": "Soil Suitability", "hi": "मिट्टी उपयुक्तता", "kn": "ಮಣ್ಣಿನ ಹೊಂದಾಣಿಕೆ"},
    "Rainfall Suitability": {"en": "Rainfall Suitability", "hi": "वर्षा उपयुक्तता", "kn": "ಮಳೆಯ ಹೊಂದಾಣಿಕೆ"},
    "Humidity Match": {"en": "Humidity Match", "hi": "आर्द्रता मेल", "kn": "ತೇವಾಂಶ ಹೊಂದಾಣಿಕೆ"},
    "Temperature Match": {"en": "Temperature Match", "hi": "तापमान मेल", "kn": "ತಾಪಮಾನ ಹೊಂದಾಣಿಕೆ"},
}

VALUE_TRANSLATIONS = {
    "High": {"en": "High", "hi": "उच्च", "kn": "ಹೆಚ್ಚು"},
    "Moderate": {"en": "Moderate", "hi": "मध्यम", "kn": "ಮಧ್ಯಮ"},
    "Low": {"en": "Low", "hi": "कम", "kn": "ಕಡಿಮೆ"},
    "Low to moderate": {"en": "Low to moderate", "hi": "कम से मध्यम", "kn": "ಕಡಿಮೆದಿಂದ ಮಧ್ಯಮ"},
    "Nitrogen-rich fertilizer": {
        "en": "Nitrogen-rich fertilizer",
        "hi": "नाइट्रोजन युक्त उर्वरक",
        "kn": "ನೈಟ್ರೋಜನ್ ಸಮೃದ್ಧ ರಸಗೊಬ್ಬರ",
    },
    "Balanced NPK fertilizer": {
        "en": "Balanced NPK fertilizer",
        "hi": "संतुलित NPK उर्वरक",
        "kn": "ಸಮತೋಲನ NPK ರಸಗೊಬ್ಬರ",
    },
    "Phosphorus and nitrogen mix": {
        "en": "Phosphorus and nitrogen mix",
        "hi": "फॉस्फोरस और नाइट्रोजन मिश्रण",
        "kn": "ಫಾಸ್ಫರಸ್ ಮತ್ತು ನೈಟ್ರೋಜನ್ ಮಿಶ್ರಣ",
    },
    "Potash and organic compost": {
        "en": "Potash and organic compost",
        "hi": "पोटाश और जैविक खाद",
        "kn": "ಪೊಟಾಶ್ ಮತ್ತು ಸಾವಯವ ಗೊಬ್ಬರ",
    },
    "Nitrogen and potassium rich": {
        "en": "Nitrogen and potassium rich",
        "hi": "नाइट्रोजन और पोटैशियम युक्त",
        "kn": "ನೈಟ್ರೋಜನ್ ಮತ್ತು ಪೊಟ್ಯಾಸಿಯಮ್ ಸಮೃದ್ಧ",
    },
    "Low-input bio-fertilizer": {
        "en": "Low-input bio-fertilizer",
        "hi": "कम-इनपुट जैव उर्वरक",
        "kn": "ಕಡಿಮೆ ಇನ್‌ಪುಟ್ ಜೈವ ಗೊಬ್ಬರ",
    },
    "Calcium and organic compost": {
        "en": "Calcium and organic compost",
        "hi": "कैल्शियम और जैविक खाद",
        "kn": "ಕ್ಯಾಲ್ಸಿಯಂ ಮತ್ತು ಸಾವಯವ ಗೊಬ್ಬರ",
    },
    "Farmyard manure and NPK": {
        "en": "Farmyard manure and NPK",
        "hi": "गोबर खाद और NPK",
        "kn": "ಗೋಮಯ ಗೊಬ್ಬರ ಮತ್ತು NPK",
    },
}

REASON_TRANSLATIONS = {
    "High rainfall suits water-intensive rice.": {
        "en": "High rainfall suits water-intensive rice.",
        "hi": "अधिक वर्षा होने के कारण धान की खेती उपयुक्त है।",
        "kn": "ಹೆಚ್ಚಿನ ಮಳೆಯ ಕಾರಣ ಅಕ್ಕಿ ಬೆಳೆ ಸೂಕ್ತವಾಗಿದೆ.",
    },
    "High humidity supports healthy rice growth.": {
        "en": "High humidity supports healthy rice growth.",
        "hi": "उच्च आर्द्रता धान की स्वस्थ वृद्धि में मदद करती है।",
        "kn": "ಹೆಚ್ಚಿನ ತೇವಾಂಶ ಅಕ್ಕಿ ಬೆಳೆ ಬೆಳವಣಿಗೆಗೆ ಅನುಕೂಲಕರವಾಗಿದೆ.",
    },
    "Monsoon season is favorable for rice.": {
        "en": "Monsoon season is favorable for rice.",
        "hi": "मानसून का मौसम धान के लिए अनुकूल है।",
        "kn": "ಮಳೆಗಾಲ ಅಕ್ಕಿ ಬೆಳೆಗಾಗಿ ಅನುಕೂಲಕರವಾಗಿದೆ.",
    },
    "Cool-to-moderate temperature suits wheat.": {
        "en": "Cool-to-moderate temperature suits wheat.",
        "hi": "ठंडा से मध्यम तापमान गेहूं के लिए उपयुक्त है।",
        "kn": "ತಂಪುದಿಂದ ಮಧ್ಯಮ ತಾಪಮಾನ ಗೋಧಿಗೆ ಸೂಕ್ತವಾಗಿದೆ.",
    },
    "Moderate humidity is good for wheat.": {
        "en": "Moderate humidity is good for wheat.",
        "hi": "मध्यम आर्द्रता गेहूं के लिए अच्छी है।",
        "kn": "ಮಧ್ಯಮ ತೇವಾಂಶ ಗೋಧಿಗೆ ಉತ್ತಮವಾಗಿದೆ.",
    },
    "Controlled rainfall prevents waterlogging.": {
        "en": "Controlled rainfall prevents waterlogging.",
        "hi": "नियंत्रित वर्षा जलभराव को रोकती है।",
        "kn": "ನಿಯಂತ್ರಿತ ಮಳೆ ನೀರು ನಿಲ್ಲುವಿಕೆಯನ್ನು ತಡೆಯುತ್ತದೆ.",
    },
    "Winter is a common wheat growing season.": {
        "en": "Winter is a common wheat growing season.",
        "hi": "सर्दी गेहूं की सामान्य खेती का मौसम है।",
        "kn": "ಚಳಿಗಾಲ ಗೋಧಿ ಬೆಳೆಸುವ ಸಾಮಾನ್ಯ ಕಾಲವಾಗಿದೆ.",
    },
    "Warm temperature range matches maize needs.": {
        "en": "Warm temperature range matches maize needs.",
        "hi": "गर्म तापमान सीमा मक्का के लिए उपयुक्त है।",
        "kn": "ಬೆಚ್ಚಗಿನ ತಾಪಮಾನ ಮಿತಿಯು ಮೆಕ್ಕೆಜೋಳಕ್ಕೆ ಸೂಕ್ತವಾಗಿದೆ.",
    },
    "Moderate rainfall is ideal for maize.": {
        "en": "Moderate rainfall is ideal for maize.",
        "hi": "मध्यम वर्षा मक्का के लिए आदर्श है।",
        "kn": "ಮಧ್ಯಮ ಮಳೆ ಮೆಕ್ಕೆಜೋಳಕ್ಕೆ ಆದರ್ಶವಾಗಿದೆ.",
    },
    "Mid-level humidity supports maize.": {
        "en": "Mid-level humidity supports maize.",
        "hi": "मध्यम आर्द्रता मक्का को समर्थन देती है।",
        "kn": "ಮಧ್ಯಮ ತೇವಾಂಶ ಮೆಕ್ಕೆಜೋಳ ಬೆಳೆಗೆ ಸಹಾಯಕವಾಗಿದೆ.",
    },
    "Warm climate supports cotton development.": {
        "en": "Warm climate supports cotton development.",
        "hi": "गर्म जलवायु कपास की वृद्धि के लिए अच्छी है।",
        "kn": "ಬೆಚ್ಚಗಿನ ಹವಾಮಾನ ಹತ್ತಿ ಬೆಳವಣಿಗೆಗೆ ಅನುಕೂಲಕರವಾಗಿದೆ.",
    },
    "Low-to-moderate rainfall fits cotton.": {
        "en": "Low-to-moderate rainfall fits cotton.",
        "hi": "कम से मध्यम वर्षा कपास के लिए उपयुक्त है।",
        "kn": "ಕಡಿಮೆದಿಂದ ಮಧ್ಯಮ ಮಳೆ ಹತ್ತಿಗೆ ಸೂಕ್ತವಾಗಿದೆ.",
    },
    "Lower humidity reduces pest risk in cotton.": {
        "en": "Lower humidity reduces pest risk in cotton.",
        "hi": "कम आर्द्रता कपास में कीट जोखिम कम करती है।",
        "kn": "ಕಡಿಮೆ ತೇವಾಂಶ ಹತ್ತಿಯಲ್ಲಿ ಕೀಟದ ಅಪಾಯವನ್ನು ಕಡಿಮೆ ಮಾಡುತ್ತದೆ.",
    },
    "Summer supports cotton crop cycle.": {
        "en": "Summer supports cotton crop cycle.",
        "hi": "गर्मी का मौसम कपास फसल चक्र के लिए अच्छा है।",
        "kn": "ಬೆಚ್ಚಗಿನ ಕಾಲ ಹತ್ತಿ ಬೆಳೆ ಚಕ್ರಕ್ಕೆ ಅನುಕೂಲಕರವಾಗಿದೆ.",
    },
    "Hot weather supports sugarcane growth.": {
        "en": "Hot weather supports sugarcane growth.",
        "hi": "गर्म मौसम गन्ने की वृद्धि के लिए उपयुक्त है।",
        "kn": "ಬಿಸಿ ಹವಾಮಾನ ಕಬ್ಬು ಬೆಳವಣಿಗೆಗೆ ಅನುಕೂಲಕರವಾಗಿದೆ.",
    },
    "Sugarcane performs well in higher rainfall.": {
        "en": "Sugarcane performs well in higher rainfall.",
        "hi": "अधिक वर्षा में गन्ना अच्छी उपज देता है।",
        "kn": "ಹೆಚ್ಚಿನ ಮಳೆಯಲ್ಲೂ ಕಬ್ಬು ಉತ್ತಮವಾಗಿ ಬೆಳೆಯುತ್ತದೆ.",
    },
    "Humid conditions support sugarcane yield.": {
        "en": "Humid conditions support sugarcane yield.",
        "hi": "आर्द्र परिस्थितियां गन्ने की उपज बढ़ाती हैं।",
        "kn": "ತೇವಾಂಶ ಹೆಚ್ಚಿರುವ ಪರಿಸ್ಥಿತಿ ಕಬ್ಬಿನ ಉತ್ಪಾದನೆಯನ್ನು ಹೆಚ್ಚಿಸುತ್ತದೆ.",
    },
    "Current season is suitable for sugarcane.": {
        "en": "Current season is suitable for sugarcane.",
        "hi": "वर्तमान मौसम गन्ने के लिए उपयुक्त है।",
        "kn": "ಪ್ರಸ್ತುತ ಋತು ಕಬ್ಬಿಗೆ ಸೂಕ್ತವಾಗಿದೆ.",
    },
    "Millets are ideal for low-rainfall regions.": {
        "en": "Millets are ideal for low-rainfall regions.",
        "hi": "कम वर्षा वाले क्षेत्रों के लिए मिलेट्स उपयुक्त हैं।",
        "kn": "ಕಡಿಮೆ ಮಳೆಯ ಪ್ರದೇಶಗಳಿಗೆ ಮಿಲ್ಲೆಟ್ಸ್ ಸೂಕ್ತವಾಗಿವೆ.",
    },
    "Warm temperatures suit millets.": {
        "en": "Warm temperatures suit millets.",
        "hi": "गर्म तापमान मिलेट्स के लिए अनुकूल है।",
        "kn": "ಬೆಚ್ಚಗಿನ ತಾಪಮಾನ ಮಿಲ್ಲೆಟ್ಸ್‌ಗೆ ಸೂಕ್ತವಾಗಿದೆ.",
    },
    "Lower humidity favors drought-tolerant crops.": {
        "en": "Lower humidity favors drought-tolerant crops.",
        "hi": "कम आर्द्रता सूखा-सहनशील फसलों के लिए बेहतर है।",
        "kn": "ಕಡಿಮೆ ತೇವಾಂಶ ಬರ ತಾಳುವ ಬೆಳೆಗಳಿಗೆ ಅನುಕೂಲಕರವಾಗಿದೆ.",
    },
    "Groundnut prefers warm conditions.": {
        "en": "Groundnut prefers warm conditions.",
        "hi": "मूंगफली गर्म परिस्थितियों में बेहतर होती है।",
        "kn": "ಕಡಲೆಕಾಯಿ ಬೆಚ್ಚಗಿನ ಪರಿಸ್ಥಿತಿಯಲ್ಲಿ ಉತ್ತಮವಾಗಿ ಬೆಳೆಯುತ್ತದೆ.",
    },
    "Moderate rainfall helps pod formation.": {
        "en": "Moderate rainfall helps pod formation.",
        "hi": "मध्यम वर्षा फलियों के विकास में मदद करती है।",
        "kn": "ಮಧ್ಯಮ ಮಳೆ ಕಾಯಿ ರೂಪುಗೊಳ್ಳಲು ಸಹಾಯ ಮಾಡುತ್ತದೆ.",
    },
    "Balanced humidity supports groundnut.": {
        "en": "Balanced humidity supports groundnut.",
        "hi": "संतुलित आर्द्रता मूंगफली के लिए अच्छी है।",
        "kn": "ಸಮತೋಲನ ತೇವಾಂಶ ಕಡಲೆಕಾಯಿಗೆ ಅನುಕೂಲಕರವಾಗಿದೆ.",
    },
    "Ragi can thrive in limited rainfall.": {
        "en": "Ragi can thrive in limited rainfall.",
        "hi": "रागी कम वर्षा में भी अच्छी तरह बढ़ती है।",
        "kn": "ರಾಗಿ ಕಡಿಮೆ ಮಳೆಯಲ್ಲಿಯೂ ಚೆನ್ನಾಗಿ ಬೆಳೆಯುತ್ತದೆ.",
    },
    "Mild temperature range suits ragi.": {
        "en": "Mild temperature range suits ragi.",
        "hi": "हल्का तापमान रागी के लिए उपयुक्त है।",
        "kn": "ಮಂದ ತಾಪಮಾನ ರಾಗಿ ಬೆಳೆಗಾಗಿ ಸೂಕ್ತವಾಗಿದೆ.",
    },
    "Moderate humidity supports ragi crop.": {
        "en": "Moderate humidity supports ragi crop.",
        "hi": "मध्यम आर्द्रता रागी फसल के लिए अच्छी है।",
        "kn": "ಮಧ್ಯಮ ತೇವಾಂಶ ರಾಗಿ ಬೆಳೆಗೆ ಅನುಕೂಲಕರವಾಗಿದೆ.",
    },
    "Season aligns with ragi cultivation window.": {
        "en": "Season aligns with ragi cultivation window.",
        "hi": "यह मौसम रागी की खेती के लिए उपयुक्त है।",
        "kn": "ಈ ಋತು ರಾಗಿ ಬೆಳೆಸುವ ಅವಧಿಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ.",
    },
}

PDF_TEXT = {
    "en": {
        "title": "AI-Based Explainable Crop Recommendation Report",
        "generated_by": "Generated by: AgriXplain AI",
        "dept": "Department of Artificial Intelligence and Machine Learning, BMSIT",
        "farmer_inputs": "Farmer Inputs",
        "recommendation_results": "Recommendation Results",
        "explainability": "Explainability Analysis",
        "crop_info": "Crop Information",
        "summary": "Recommendation Summary",
        "rank_table": "Recommendation Ranking",
        "rank": "Rank",
        "crop": "Crop",
        "score": "Suitability Score",
        "best_match": "Best Match Crop",
        "alternatives": "Alternative Crops",
        "water": "Water Requirement",
        "fertilizer": "Fertilizer Suggestion",
        "climate": "Suitable Climate",
        "soil_compatibility": "Soil Compatibility",
        "why_first": "Why this crop ranked first?",
        "alt_section": "Alternative Crops",
        "footer_team": "Team: Aira, Shank, Samith",
        "footer_dept": "Department of AIML, BMSIT",
        "excellent": "Excellent",
        "moderate": "Moderate",
        "low": "Low",
    },
    "hi": {
        "title": "एआई आधारित व्याख्यात्मक फसल अनुशंसा रिपोर्ट",
        "generated_by": "द्वारा जनरेटेड: AgriXplain AI",
        "dept": "कृत्रिम बुद्धिमत्ता और मशीन लर्निंग विभाग, BMSIT",
        "farmer_inputs": "किसान इनपुट",
        "recommendation_results": "अनुशंसा परिणाम",
        "explainability": "व्याख्यात्मक विश्लेषण",
        "crop_info": "फसल जानकारी",
        "summary": "अनुशंसा सारांश",
        "rank_table": "अनुशंसा रैंकिंग",
        "rank": "रैंक",
        "crop": "फसल",
        "score": "उपयुक्तता स्कोर",
        "best_match": "सर्वश्रेष्ठ फसल",
        "alternatives": "वैकल्पिक फसलें",
        "water": "पानी की आवश्यकता",
        "fertilizer": "उर्वरक सुझाव",
        "climate": "उपयुक्त जलवायु",
        "soil_compatibility": "मिट्टी अनुकूलता",
        "why_first": "यह फसल पहली क्यों आई?",
        "alt_section": "वैकल्पिक फसलें",
        "footer_team": "टीम: Aira, Shank, Samith",
        "footer_dept": "AIML विभाग, BMSIT",
        "excellent": "उत्तम",
        "moderate": "मध्यम",
        "low": "कम",
    },
    "kn": {
        "title": "ಎಐ ಆಧಾರಿತ ವಿವರಿಸಬಹುದಾದ ಬೆಳೆ ಶಿಫಾರಸು ವರದಿ",
        "generated_by": "ರಚಿಸಿದ್ದು: AgriXplain AI",
        "dept": "ಕೃತಕ ಬುದ್ಧಿಮತ್ತೆ ಮತ್ತು ಯಂತ್ರ ಕಲಿಕೆ ವಿಭಾಗ, BMSIT",
        "farmer_inputs": "ರೈತರ ಇನ್‌ಪುಟ್‌ಗಳು",
        "recommendation_results": "ಶಿಫಾರಸು ಫಲಿತಾಂಶಗಳು",
        "explainability": "ವಿವರಣಾತ್ಮಕ ವಿಶ್ಲೇಷಣೆ",
        "crop_info": "ಬೆಳೆ ಮಾಹಿತಿ",
        "summary": "ಶಿಫಾರಸು ಸಾರಾಂಶ",
        "rank_table": "ಶಿಫಾರಸು ಕ್ರಮಾಂಕ",
        "rank": "ರ್ಯಾಂಕ್",
        "crop": "ಬೆಳೆ",
        "score": "ಹೊಂದಾಣಿಕೆ ಅಂಕೆ",
        "best_match": "ಅತ್ಯುತ್ತಮ ಬೆಳೆ",
        "alternatives": "ಪರ್ಯಾಯ ಬೆಳೆಗಳು",
        "water": "ನೀರಿನ ಅವಶ್ಯಕತೆ",
        "fertilizer": "ರಸಗೊಬ್ಬರ ಸಲಹೆ",
        "climate": "ಸೂಕ್ತ ಹವಾಮಾನ",
        "soil_compatibility": "ಮಣ್ಣಿನ ಹೊಂದಾಣಿಕೆ",
        "why_first": "ಈ ಬೆಳೆ ಮೊದಲ ಸ್ಥಾನ ಪಡೆದ ಕಾರಣ?",
        "alt_section": "ಪರ್ಯಾಯ ಬೆಳೆಗಳು",
        "footer_team": "ತಂಡ: Aira, Shank, Samith",
        "footer_dept": "AIML ವಿಭಾಗ, BMSIT",
        "excellent": "ಅತ್ಯುತ್ತಮ",
        "moderate": "ಮಧ್ಯಮ",
        "low": "ಕಡಿಮೆ",
    },
}


def clamp_percent(value):
    """Keep percentage values between 0 and 100."""
    return max(0, min(100, int(value)))


def translate_text(text, lang):
    """Translate known strings using local dictionaries."""
    # Translate dynamic soil compatibility sentence.
    if "supports" in text and "cultivation." in text:
        parts = text.split(" supports ")
        if len(parts) == 2:
            soil_name = parts[0]
            crop_key = parts[1].replace(" cultivation.", "").strip().title()
            crop_local = crop_name(crop_key, lang)
            if lang == "hi":
                return f"{soil_name} मिट्टी {crop_local} की खेती के लिए उपयुक्त है।"
            if lang == "kn":
                return f"{soil_name} ಮಣ್ಣು {crop_local} ಬೆಳೆಗಾಗಿ ಅನುಕೂಲಕರವಾಗಿದೆ."
            return text

    if text in REASON_TRANSLATIONS:
        return REASON_TRANSLATIONS[text].get(lang, text)
    if text in VALUE_TRANSLATIONS:
        return VALUE_TRANSLATIONS[text].get(lang, text)
    if text == "This crop matches most of your input factors.":
        return {
            "en": "This crop matches most of your input factors.",
            "hi": "यह फसल आपके अधिकांश इनपुट कारकों से मेल खाती है।",
            "kn": "ಈ ಬೆಳೆ ನಿಮ್ಮ ಹೆಚ್ಚಿನ ಇನ್‌ಪುಟ್ ಅಂಶಗಳಿಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ.",
        }.get(lang, text)
    return text


def crop_name(crop, lang):
    """Translate crop name."""
    return CROP_NAME_TRANSLATIONS.get(crop, {}).get(lang, crop)


def translate_soil(soil, lang):
    """Translate soil type label."""
    return SOIL_TYPE_TRANSLATIONS.get(soil, {}).get(lang, soil)


def translate_season(season, lang):
    """Translate season label."""
    return SEASON_TRANSLATIONS.get(season, {}).get(lang, season)


def translate_climate(climate, lang):
    """Translate climate description."""
    return CLIMATE_TRANSLATIONS.get(climate, {}).get(lang, climate)


def translate_metric_label(label, lang):
    """Translate explainability metric title."""
    return METRIC_LABEL_TRANSLATIONS.get(label, {}).get(lang, label)


def format_input_context(inputs, lang):
    """Build translated input context sentence for result page."""
    soil = translate_soil(inputs.get("soil", ""), lang)
    season = translate_season(inputs.get("season", ""), lang)
    temperature = inputs.get("temperature", 0)
    humidity = inputs.get("humidity", 0)
    rainfall = inputs.get("rainfall", 0)
    templates = {
        "en": (
            f"Input Context: {soil}, {season}, {temperature}°C, "
            f"{humidity}% humidity, {rainfall} mm rainfall."
        ),
        "hi": (
            f"इनपुट संदर्भ: {soil}, {season}, {temperature}°C, "
            f"{humidity}% आर्द्रता, {rainfall} मिमी वर्षा।"
        ),
        "kn": (
            f"ಇನ್‌ಪುಟ್ ಸಂದರ್ಭ: {soil}, {season}, {temperature}°C, "
            f"{humidity}% ತೇವಾಂಶ, {rainfall} ಮಿಮೀ ಮಳೆ."
        ),
    }
    return templates.get(lang, templates["en"])


def evaluate_crop(crop, soil, temperature, humidity, rainfall, season):
    """
    Score each crop using simple rule checks.
    Higher score = better suitability.
    """
    score = 0
    reasons = []

    # Soil-based scoring.
    if soil in CROP_DETAILS[crop]["soil_match"]:
        score += 25
        reasons.append(f"{soil} supports {crop.lower()} cultivation.")

    # Crop-specific rule sets.
    if crop == "Rice":
        if rainfall > 200:
            score += 25
            reasons.append("High rainfall suits water-intensive rice.")
        if humidity > 75:
            score += 20
            reasons.append("High humidity supports healthy rice growth.")
        if season == "Monsoon":
            score += 10
            reasons.append("Monsoon season is favorable for rice.")

    elif crop == "Wheat":
        if 10 <= temperature <= 25:
            score += 20
            reasons.append("Cool-to-moderate temperature suits wheat.")
        if 40 <= humidity <= 65:
            score += 15
            reasons.append("Moderate humidity is good for wheat.")
        if 60 <= rainfall <= 120:
            score += 15
            reasons.append("Controlled rainfall prevents waterlogging.")
        if season == "Winter":
            score += 10
            reasons.append("Winter is a common wheat growing season.")

    elif crop == "Maize":
        if 18 <= temperature <= 32:
            score += 20
            reasons.append("Warm temperature range matches maize needs.")
        if 60 <= rainfall <= 150:
            score += 20
            reasons.append("Moderate rainfall is ideal for maize.")
        if 45 <= humidity <= 75:
            score += 10
            reasons.append("Mid-level humidity supports maize.")

    elif crop == "Cotton":
        if 20 <= temperature <= 35:
            score += 20
            reasons.append("Warm climate supports cotton development.")
        if 50 <= rainfall <= 100:
            score += 20
            reasons.append("Low-to-moderate rainfall fits cotton.")
        if humidity < 70:
            score += 10
            reasons.append("Lower humidity reduces pest risk in cotton.")
        if season == "Summer":
            score += 10
            reasons.append("Summer supports cotton crop cycle.")

    elif crop == "Sugarcane":
        if temperature >= 24:
            score += 15
            reasons.append("Hot weather supports sugarcane growth.")
        if rainfall >= 150:
            score += 20
            reasons.append("Sugarcane performs well in higher rainfall.")
        if humidity >= 70:
            score += 15
            reasons.append("Humid conditions support sugarcane yield.")
        if season in ["Monsoon", "Summer"]:
            score += 10
            reasons.append("Current season is suitable for sugarcane.")

    elif crop == "Millets":
        if rainfall < 90:
            score += 25
            reasons.append("Millets are ideal for low-rainfall regions.")
        if 20 <= temperature <= 35:
            score += 15
            reasons.append("Warm temperatures suit millets.")
        if humidity < 65:
            score += 10
            reasons.append("Lower humidity favors drought-tolerant crops.")

    elif crop == "Groundnut":
        if 20 <= temperature <= 32:
            score += 15
            reasons.append("Groundnut prefers warm conditions.")
        if 50 <= rainfall <= 120:
            score += 20
            reasons.append("Moderate rainfall helps pod formation.")
        if humidity <= 70:
            score += 10
            reasons.append("Balanced humidity supports groundnut.")

    elif crop == "Ragi":
        if rainfall <= 120:
            score += 20
            reasons.append("Ragi can thrive in limited rainfall.")
        if 18 <= temperature <= 30:
            score += 15
            reasons.append("Mild temperature range suits ragi.")
        if humidity <= 70:
            score += 10
            reasons.append("Moderate humidity supports ragi crop.")
        if season in ["Summer", "Monsoon"]:
            score += 10
            reasons.append("Season aligns with ragi cultivation window.")

    return score, reasons


def build_explainability(soil, temperature, humidity, rainfall):
    """Create easy-to-understand influence percentages."""
    soil_score = 90 if soil in ["Black Soil", "Clay Soil"] else 75
    rain_score = clamp_percent((rainfall / 300) * 100)
    humidity_score = clamp_percent(humidity)
    temp_score = clamp_percent(100 - abs(26 - temperature) * 4)
    return {
        "Soil Suitability": soil_score,
        "Rainfall Suitability": rain_score,
        "Humidity Match": humidity_score,
        "Temperature Match": temp_score,
    }


def metric_comment(metric_name, score, soil, lang="en"):
    """Return compact dynamic explanation text by score band."""
    if metric_name == "Soil Suitability":
        if score >= 75:
            return {
                "en": f"{soil} strongly supports this crop.",
                "hi": f"{soil} मिट्टी इस फसल के लिए अत्यधिक उपयुक्त है।",
                "kn": f"{soil} ಮಣ್ಣು ಈ ಬೆಳೆಗೆ ಅತ್ಯಂತ ಅನುಕೂಲಕರವಾಗಿದೆ.",
            }[lang]
        if score >= 45:
            return {
                "en": f"{soil} is moderately suitable for this crop.",
                "hi": f"{soil} मिट्टी इस फसल के लिए मध्यम रूप से उपयुक्त है।",
                "kn": f"{soil} ಮಣ್ಣು ಈ ಬೆಳೆಗೆ ಮಧ್ಯಮವಾಗಿ ಸೂಕ್ತವಾಗಿದೆ.",
            }[lang]
        return {
            "en": f"{soil} has weak compatibility for this crop.",
            "hi": f"{soil} मिट्टी इस फसल के लिए कम उपयुक्त है।",
            "kn": f"{soil} ಮಣ್ಣು ಈ ಬೆಳೆಗೆ ಕಡಿಮೆ ಹೊಂದಾಣಿಕೆಯನ್ನು ಹೊಂದಿದೆ.",
        }[lang]

    if metric_name == "Rainfall Suitability":
        if score >= 75:
            return {"en": "Current rainfall is within a strong suitability range.", "hi": "वर्तमान वर्षा उपयुक्त सीमा में है।", "kn": "ಪ್ರಸ್ತುತ ಮಳೆಯ ಪ್ರಮಾಣ ಸೂಕ್ತ ಮಿತಿಯಲ್ಲಿದೆ."}[lang]
        if score >= 45:
            return {"en": "Current rainfall is close to the preferred range.", "hi": "वर्तमान वर्षा पसंदीदा सीमा के करीब है।", "kn": "ಪ್ರಸ್ತುತ ಮಳೆಯ ಪ್ರಮಾಣ ಆದರ್ಶ ಮಿತಿಗೆ ಹತ್ತಿರವಾಗಿದೆ."}[lang]
        return {"en": "Current rainfall is lower or higher than the ideal range.", "hi": "वर्तमान वर्षा आदर्श सीमा से कम या अधिक है।", "kn": "ಪ್ರಸ್ತುತ ಮಳೆಯ ಪ್ರಮಾಣ ಆದರ್ಶ ಮಿತಿಗಿಂತ ಕಡಿಮೆ ಅಥವಾ ಹೆಚ್ಚು ಇದೆ."}[lang]

    if metric_name == "Humidity Match":
        if score >= 75:
            return {"en": "Humidity strongly matches crop requirements.", "hi": "आर्द्रता फसल की आवश्यकता से अच्छी तरह मेल खाती है।", "kn": "ತೇವಾಂಶ ಬೆಳೆ ಅವಶ್ಯಕತೆಗಳಿಗೆ ಉತ್ತಮವಾಗಿ ಹೊಂದಿದೆ."}[lang]
        if score >= 45:
            return {"en": "Humidity partially matches crop requirements.", "hi": "आर्द्रता आंशिक रूप से फसल आवश्यकताओं से मेल खाती है।", "kn": "ತೇವಾಂಶ ಬೆಳೆ ಅವಶ್ಯಕತೆಗಳಿಗೆ ಭಾಗಶಃ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ."}[lang]
        return {"en": "Humidity has weak suitability for this crop.", "hi": "आर्द्रता इस फसल के लिए कम उपयुक्त है।", "kn": "ತೇವಾಂಶ ಈ ಬೆಳೆಗೆ ಕಡಿಮೆ ಅನುಕೂಲಕರವಾಗಿದೆ."}[lang]

    if metric_name == "Temperature Match":
        if score >= 75:
            return {"en": "Temperature is close to optimal growth conditions.", "hi": "तापमान आदर्श वृद्धि स्थितियों के करीब है।", "kn": "ತಾಪಮಾನ ಆದರ್ಶ ಬೆಳವಣಿಗೆ ಪರಿಸ್ಥಿತಿಗಳಿಗೆ ಹತ್ತಿರವಾಗಿದೆ."}[lang]
        if score >= 45:
            return {"en": "Temperature is moderately suitable for healthy growth.", "hi": "तापमान स्वस्थ वृद्धि के लिए मध्यम रूप से उपयुक्त है।", "kn": "ತಾಪಮಾನ ಆರೋಗ್ಯಕರ ಬೆಳವಣಿಗೆಗೆ ಮಧ್ಯಮವಾಗಿ ಸೂಕ್ತವಾಗಿದೆ."}[lang]
        return {"en": "Temperature is far from the optimal growth range.", "hi": "तापमान आदर्श वृद्धि सीमा से दूर है।", "kn": "ತಾಪಮಾನ ಆದರ್ಶ ಬೆಳವಣಿಗೆ ಮಿತಿಯಿಂದ ದೂರವಾಗಿದೆ."}[lang]

    return {"en": "Suitability is based on input match quality.", "hi": "उपयुक्तता इनपुट के मेल पर आधारित है।", "kn": "ಹೊಂದಾಣಿಕೆ ಇನ್‌ಪುಟ್ ಗುಣಮಟ್ಟದ ಮೇಲೆ ಅವಲಂಬಿತವಾಗಿದೆ."}[lang]


def build_explainability_details(explainability_scores, soil, lang="en"):
    """Build explainability cards with percentage + dynamic explanation."""
    details = []
    soil_display = translate_soil(soil, lang)
    for label, value in explainability_scores.items():
        details.append(
            {
                "label": translate_metric_label(label, lang),
                "value": value,
                "comment": metric_comment(label, value, soil_display, lang),
            }
        )
    return details


def build_result_translations(
    best_crop,
    reason_points,
    alternatives,
    details,
    explainability_scores,
    soil,
    ranking,
    inputs,
    alternative_details,
):
    """Create translated result content for instant frontend language switching."""
    translated = {}
    for lang in ["en", "hi", "kn"]:
        soil_list = ", ".join(translate_soil(s, lang) for s in details.get("soil_match", []))
        alt_rows = []
        for alt in alternative_details:
            crop_local = crop_name(alt["crop"], lang)
            alt_rows.append(
                {
                    "crop": crop_local,
                    "score": alt["score"],
                    "note": {
                        "en": f"{crop_local} is a practical alternative under similar farm conditions.",
                        "hi": f"{crop_local} समान कृषि परिस्थितियों में एक व्यावहारिक विकल्प है।",
                        "kn": f"{crop_local} ಸಮಾನ ಕೃಷಿ ಪರಿಸ್ಥಿತಿಯಲ್ಲಿ ಪ್ರಾಯೋಗಿಕ ಪರ್ಯಾಯವಾಗಿದೆ.",
                    }[lang],
                }
            )
        translated[lang] = {
            "crop_name": crop_name(best_crop, lang),
            "explanation": [translate_text(point, lang) for point in reason_points],
            "water": translate_text(details["water"], lang),
            "fertilizer": translate_text(details["fertilizer"], lang),
            "climate": translate_climate(details["climate"], lang),
            "soil_compatibility": soil_list,
            "input_context": format_input_context(inputs, lang),
            "alternatives": [crop_name(item, lang) for item in alternatives],
            "ranking": [
                {
                    "rank": row["rank"],
                    "crop": crop_name(row["crop"], lang),
                    "score": row["score"],
                }
                for row in ranking[:5]
            ],
            "recommendation_summary": {
                "en": (
                    f"{best_crop} ranked first because the provided rainfall, humidity, "
                    f"temperature, and soil conditions strongly match its cultivation needs."
                ),
                "hi": (
                    f"{crop_name(best_crop, 'hi')} पहले स्थान पर है क्योंकि दी गई वर्षा, आर्द्रता, "
                    f"तापमान और मिट्टी की स्थिति इसकी खेती आवश्यकताओं से मेल खाती है।"
                ),
                "kn": (
                    f"{crop_name(best_crop, 'kn')} ಮೊದಲ ಸ್ಥಾನ ಪಡೆದಿದೆ ಏಕೆಂದರೆ ನೀಡಿದ ಮಳೆ, ತೇವಾಂಶ, "
                    f"ತಾಪಮಾನ ಮತ್ತು ಮಣ್ಣಿನ ಪರಿಸ್ಥಿತಿಗಳು ಈ ಬೆಳೆಯ ಕೃಷಿ ಅವಶ್ಯಕತೆಗಳಿಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತವೆ."
                ),
            }[lang],
            "alternative_details": alt_rows,
            "explainability_details": build_explainability_details(explainability_scores, soil, lang),
        }
    return translated


def normalize_score(raw_score, top_score):
    """Convert raw score to percentage for ranking view."""
    if top_score <= 0:
        return 0
    return clamp_percent(round((raw_score / top_score) * 100))


def score_band(score):
    """Return score band label key."""
    if score >= 75:
        return "excellent"
    if score >= 45:
        return "moderate"
    return "low"


@app.route("/")
def home():
    """Home page route."""
    return render_template("index.html")


@app.route("/recommend", methods=["GET", "POST"])
def recommend():
    """Form page + recommendation calculation."""
    if request.method == "GET":
        return render_template("recommend.html")

    # Read and sanitize user form inputs.
    soil = request.form.get("soil_type", "")
    season = request.form.get("season", "")
    temperature = float(request.form.get("temperature", 0))
    humidity = float(request.form.get("humidity", 0))
    rainfall = float(request.form.get("rainfall", 0))

    # Evaluate all crops and sort by score.
    crop_scores = {}
    crop_reasons = {}
    for crop in CROP_DETAILS:
        score, reasons = evaluate_crop(crop, soil, temperature, humidity, rainfall, season)
        crop_scores[crop] = score
        crop_reasons[crop] = reasons

    sorted_crops = sorted(crop_scores.items(), key=lambda item: item[1], reverse=True)
    best_crop = sorted_crops[0][0]
    alternatives = [name for name, _ in sorted_crops[1:4]]
    explainability = build_explainability(soil, temperature, humidity, rainfall)
    explainability_details = build_explainability_details(explainability, soil, "en")
    top_raw = sorted_crops[0][1] if sorted_crops else 1
    ranking = [
        {
            "rank": idx + 1,
            "crop": crop,
            "score": normalize_score(raw, top_raw),
        }
        for idx, (crop, raw) in enumerate(sorted_crops[:5])
    ]
    recommendation_summary = (
        f"{best_crop} ranked first because the provided rainfall, humidity, "
        f"temperature, and soil conditions strongly match its cultivation needs."
    )
    alternative_details = []
    for item in ranking[1:4]:
        alternative_details.append(
            {
                "crop": item["crop"],
                "score": item["score"],
                "note": f"{item['crop']} is a practical alternative under similar farm conditions.",
            }
        )

    context = {
        "recommended_crop": best_crop,
        "details": CROP_DETAILS[best_crop],
        "reason_points": crop_reasons[best_crop] or ["This crop matches most of your input factors."],
        "alternatives": alternatives,
        "explainability": explainability,
        "explainability_details": explainability_details,
        "ranking": ranking,
        "recommendation_summary": recommendation_summary,
        "alternative_details": alternative_details,
        "inputs": {
            "soil": soil,
            "season": season,
            "temperature": temperature,
            "humidity": humidity,
            "rainfall": rainfall,
        },
        "result_translations": build_result_translations(
            best_crop,
            crop_reasons[best_crop] or ["This crop matches most of your input factors."],
            alternatives,
            CROP_DETAILS[best_crop],
            explainability,
            soil,
            ranking,
            {
                "soil": soil,
                "season": season,
                "temperature": temperature,
                "humidity": humidity,
                "rainfall": rainfall,
            },
            alternative_details,
        ),
    }
    return render_template("result.html", **context)


@app.route("/export-pdf", methods=["POST"])
def export_pdf():
    """
    Export a simple recommendation report as PDF.
    Uses ReportLab so students can demonstrate printable farmer reports.
    """
    from datetime import datetime

    from reportlab.graphics import renderPDF
    from reportlab.graphics.barcode import qr
    from reportlab.graphics.shapes import Drawing
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4
    from reportlab.pdfgen import canvas

    # Read values sent from result page.
    lang = request.form.get("lang", "en")
    text = PDF_TEXT.get(lang, PDF_TEXT["en"])
    recommended_crop = request.form.get("recommended_crop", "Not Available")
    soil = request.form.get("soil", "-")
    season = request.form.get("season", "-")
    temperature = request.form.get("temperature", "-")
    humidity = request.form.get("humidity", "-")
    rainfall = request.form.get("rainfall", "-")
    water = request.form.get("water", "-")
    fertilizer = request.form.get("fertilizer", "-")
    climate = request.form.get("climate", "-")
    soil_compatibility = request.form.get("soil_compatibility", "-")
    alternatives = request.form.get("alternatives", "-")
    reasons = request.form.get("reasons", "-")
    ranking_rows = request.form.get("ranking_rows", "")
    explain_rows = request.form.get("explain_rows", "")
    best_summary = request.form.get("best_summary", "")
    alt_details = request.form.get("alternative_details", "")

    # Build in-memory PDF file.
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4  # noqa: F841
    y = height - 50

    # Cover header
    pdf.setFillColorRGB(0.05, 0.22, 0.14)
    pdf.roundRect(35, y - 70, 525, 78, 12, fill=1, stroke=0)
    pdf.setFillColor(colors.white)
    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(48, y - 20, text["title"])
    pdf.setFont("Helvetica", 10)
    pdf.drawString(48, y - 38, text["generated_by"])
    pdf.drawString(48, y - 54, text["dept"])
    y -= 92

    # Crop image placeholder panel
    pdf.setFillColorRGB(0.92, 0.97, 0.93)
    pdf.roundRect(35, y - 64, 525, 62, 10, fill=1, stroke=0)
    pdf.setFillColor(colors.black)
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(48, y - 22, f"{text['best_match']}: {recommended_crop}")
    pdf.setFont("Helvetica", 10)
    pdf.drawString(48, y - 40, "Crop image: available in web dashboard")
    y -= 78

    # Section: Farmer inputs
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(40, y, text["farmer_inputs"])
    y -= 15
    pdf.setStrokeColorRGB(0.78, 0.85, 0.8)
    pdf.line(40, y, 560, y)
    y -= 16
    pdf.setFont("Helvetica", 10)
    pdf.drawString(48, y, f"Soil Type: {soil}")
    y -= 14
    pdf.drawString(48, y, f"Temperature: {temperature}°C")
    y -= 14
    pdf.drawString(48, y, f"Humidity: {humidity}%")
    y -= 14
    pdf.drawString(48, y, f"Rainfall: {rainfall} mm")
    y -= 14
    pdf.drawString(48, y, f"Season: {season}")
    y -= 22

    # Section: ranking table
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(40, y, text["rank_table"])
    y -= 16
    pdf.setFont("Helvetica-Bold", 10)
    pdf.drawString(48, y, text["rank"])
    pdf.drawString(100, y, text["crop"])
    pdf.drawString(260, y, text["score"])
    y -= 12
    pdf.line(45, y, 360, y)
    y -= 12
    pdf.setFont("Helvetica", 10)
    for row in ranking_rows.split("|"):
        if not row.strip():
            continue
        rank, crop, score = row.split("~")
        pdf.drawString(48, y, rank)
        pdf.drawString(100, y, crop)
        score_num = int(score)
        if score_num >= 75:
            pdf.setFillColorRGB(0.12, 0.55, 0.24)
        elif score_num >= 45:
            pdf.setFillColorRGB(0.75, 0.56, 0.05)
        else:
            pdf.setFillColorRGB(0.72, 0.2, 0.2)
        pdf.drawString(260, y, f"{score}%")
        pdf.setFillColor(colors.black)
        y -= 14
    y -= 2
    pdf.setFont("Helvetica", 9)
    pdf.setFillColorRGB(0.12, 0.55, 0.24)
    pdf.drawString(48, y, f"■ {text['excellent']}")
    pdf.setFillColorRGB(0.75, 0.56, 0.05)
    pdf.drawString(130, y, f"■ {text['moderate']}")
    pdf.setFillColorRGB(0.72, 0.2, 0.2)
    pdf.drawString(222, y, f"■ {text['low']}")
    pdf.setFillColor(colors.black)
    y -= 8

    # Explainability
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(40, y, text["explainability"])
    y -= 16
    pdf.setFont("Helvetica", 10)
    for row in explain_rows.split("|"):
        if not row.strip():
            continue
        label, score, comment = row.split("~", 2)
        pdf.drawString(48, y, f"{label}: {score}%")
        y -= 13
        pdf.setFont("Helvetica-Oblique", 9)
        pdf.drawString(60, y, comment[:88])
        pdf.setFont("Helvetica", 10)
        y -= 14

    # New page for detailed section if space is less.
    if y < 170:
        pdf.showPage()
        y = height - 50

    # Crop info
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(40, y, text["crop_info"])
    y -= 16
    pdf.setFont("Helvetica", 10)
    pdf.drawString(48, y, f"{text['water']}: {water}")
    y -= 14
    pdf.drawString(48, y, f"{text['fertilizer']}: {fertilizer}")
    y -= 14
    pdf.drawString(48, y, f"{text['climate']}: {climate}")
    y -= 14
    pdf.drawString(48, y, f"{text['soil_compatibility']}: {soil_compatibility}")
    y -= 20

    # Why ranked first
    pdf.setFont("Helvetica-Bold", 11)
    pdf.drawString(40, y, text["why_first"])
    y -= 14
    pdf.setFont("Helvetica", 10)
    pdf.drawString(48, y, best_summary[:100])
    y -= 18

    # Alternatives with score and notes
    pdf.setFont("Helvetica-Bold", 11)
    pdf.drawString(40, y, text["alt_section"])
    y -= 14
    pdf.setFont("Helvetica", 10)
    for row in alt_details.split("|"):
        if not row.strip():
            continue
        crop, score, note = row.split("~", 2)
        pdf.drawString(48, y, f"- {crop} ({score}%)")
        y -= 12
        pdf.setFont("Helvetica-Oblique", 9)
        pdf.drawString(62, y, note[:88])
        pdf.setFont("Helvetica", 10)
        y -= 14

    # Recommendation summary
    pdf.setFont("Helvetica-Bold", 11)
    pdf.drawString(40, y, text["summary"])
    y -= 14
    pdf.setFont("Helvetica", 10)
    summary_text = (
        f"Based on the provided environmental conditions, {recommended_crop} is the most suitable crop "
        f"due to strong rainfall, humidity, and soil compatibility."
    )
    pdf.drawString(48, y, summary_text[:105])
    y -= 26

    # QR code
    qr_code = qr.QrCodeWidget(WEBSITE_URL)
    bounds = qr_code.getBounds()
    qr_w = bounds[2] - bounds[0]
    qr_h = bounds[3] - bounds[1]
    qr_size = 54
    qr_drawing = Drawing(qr_size, qr_size, transform=[qr_size / qr_w, 0, 0, qr_size / qr_h, 0, 0])
    qr_drawing.add(qr_code)
    renderPDF.draw(qr_drawing, pdf, 495, 45)

    # Footer
    pdf.setFillColorRGB(0.15, 0.15, 0.15)
    pdf.setFont("Helvetica", 9)
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    pdf.drawString(40, 70, text["generated_by"])
    pdf.drawString(40, 56, f"Date and Time: {now_str}")
    pdf.drawString(40, 42, text["footer_team"])
    pdf.drawString(40, 28, text["footer_dept"])

    pdf.showPage()
    pdf.save()

    buffer.seek(0)
    return send_file(
        buffer,
        as_attachment=True,
        download_name="crop_recommendation_report.pdf",
        mimetype="application/pdf",
    )


@app.route("/about")
def about():
    """About page route."""
    return render_template("about.html")


if __name__ == "__main__":
    # Run with debug=True for student development convenience.
    app.run(host="0.0.0.0", port=5000)
