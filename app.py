"""
Explainable AI-Based Crop Recommendation System
-----------------------------------------------
Simple Flask app using beginner-friendly rule-based logic.
"""

from io import BytesIO

from flask import Flask, render_template, request, send_file

app = Flask(__name__)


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


def metric_comment(metric_name, score, soil):
    """Return compact dynamic explanation text by score band."""
    if metric_name == "Soil Suitability":
        if score >= 75:
            return f"{soil} strongly supports this crop."
        if score >= 45:
            return f"{soil} is moderately suitable for this crop."
        return f"{soil} has weak compatibility for this crop."

    if metric_name == "Rainfall Suitability":
        if score >= 75:
            return "Current rainfall is within a strong suitability range."
        if score >= 45:
            return "Current rainfall is close to the preferred range."
        return "Current rainfall is lower or higher than the ideal range."

    if metric_name == "Humidity Match":
        if score >= 75:
            return "Humidity strongly matches crop requirements."
        if score >= 45:
            return "Humidity partially matches crop requirements."
        return "Humidity has weak suitability for this crop."

    if metric_name == "Temperature Match":
        if score >= 75:
            return "Temperature is close to optimal growth conditions."
        if score >= 45:
            return "Temperature is moderately suitable for healthy growth."
        return "Temperature is far from the optimal growth range."

    return "Suitability is based on input match quality."


def build_explainability_details(explainability_scores, soil):
    """Build explainability cards with percentage + dynamic explanation."""
    details = []
    for label, value in explainability_scores.items():
        details.append(
            {
                "label": label,
                "value": value,
                "comment": metric_comment(label, value, soil),
            }
        )
    return details


def build_result_translations(best_crop, reason_points, alternatives, details):
    """Create translated result content for instant frontend language switching."""
    translated = {}
    for lang in ["en", "hi", "kn"]:
        translated[lang] = {
            "crop_name": crop_name(best_crop, lang),
            "explanation": [
                translate_text(point, lang) for point in reason_points
            ],
            "water": translate_text(details["water"], lang),
            "fertilizer": translate_text(details["fertilizer"], lang),
            "alternatives": [crop_name(item, lang) for item in alternatives],
        }
    return translated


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
    explainability_details = build_explainability_details(explainability, soil)

    context = {
        "recommended_crop": best_crop,
        "details": CROP_DETAILS[best_crop],
        "reason_points": crop_reasons[best_crop] or ["This crop matches most of your input factors."],
        "alternatives": alternatives,
        "explainability": explainability,
        "explainability_details": explainability_details,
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
        ),
    }
    return render_template("result.html", **context)


@app.route("/export-pdf", methods=["POST"])
def export_pdf():
    """
    Export a simple recommendation report as PDF.
    Uses ReportLab so students can demonstrate printable farmer reports.
    """
    from reportlab.lib.pagesizes import A4
    from reportlab.pdfgen import canvas

    # Read values sent from result page.
    recommended_crop = request.form.get("recommended_crop", "Not Available")
    soil = request.form.get("soil", "-")
    season = request.form.get("season", "-")
    temperature = request.form.get("temperature", "-")
    humidity = request.form.get("humidity", "-")
    rainfall = request.form.get("rainfall", "-")
    water = request.form.get("water", "-")
    fertilizer = request.form.get("fertilizer", "-")
    climate = request.form.get("climate", "-")
    alternatives = request.form.get("alternatives", "-")
    reasons = request.form.get("reasons", "-")

    # Build in-memory PDF file.
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4
    y = height - 50

    # Header
    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(50, y, "Explainable AI-Based Crop Recommendation Report")
    y -= 26

    pdf.setFont("Helvetica", 11)
    pdf.drawString(50, y, f"Recommended Crop: {recommended_crop}")
    y -= 18
    pdf.drawString(50, y, f"Inputs: {soil}, {season}, {temperature}C, {humidity}% humidity, {rainfall} mm rainfall")
    y -= 26

    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(50, y, "Reason for Recommendation")
    y -= 18
    pdf.setFont("Helvetica", 11)
    for line in reasons.split(" | "):
        pdf.drawString(60, y, f"- {line}")
        y -= 16

    y -= 8
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(50, y, "Alternative Crops")
    y -= 18
    pdf.setFont("Helvetica", 11)
    pdf.drawString(60, y, alternatives)
    y -= 24

    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(50, y, "Cultivation Guidance")
    y -= 18
    pdf.setFont("Helvetica", 11)
    pdf.drawString(60, y, f"Water Requirement: {water}")
    y -= 16
    pdf.drawString(60, y, f"Fertilizer Suggestion: {fertilizer}")
    y -= 16
    pdf.drawString(60, y, f"Suitable Climate: {climate}")
    y -= 22
    pdf.drawString(50, y, "Generated by AgriXplain AI mini project dashboard.")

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
