// Hide the loader shortly after all resources are loaded.
window.addEventListener("load", () => {
    const loader = document.getElementById("page-loader");
    if (loader) {
        setTimeout(() => loader.classList.add("hide"), 500);
    }
});

// Mobile menu toggle for smaller screens.
const menuBtn = document.getElementById("menu-btn");
const navLinks = document.getElementById("nav-links");
if (menuBtn && navLinks) {
    menuBtn.addEventListener("click", () => {
        navLinks.classList.toggle("show");
    });
}

// Dark/light mode toggle (optional premium touch).
const themeBtn = document.getElementById("theme-toggle");
if (themeBtn) {
    themeBtn.addEventListener("click", () => {
        document.body.classList.toggle("light");
        themeBtn.textContent = document.body.classList.contains("light") ? "🌞" : "🌙";
    });
}

// Navbar UI translation labels.
const languageSelect = document.getElementById("language-select");
const translations = {
    en: {
        page_title_home: "Home | AgriXplain AI",
        page_title_recommend: "Crop Analysis | AgriXplain AI",
        page_title_result: "Recommendation Result | AgriXplain AI",
        page_title_about: "About Project | AgriXplain AI",
        lang_en: "English",
        lang_hi: "Hindi",
        lang_kn: "Kannada",
        menu_aria: "Toggle Menu",
        hero_alt: "Smart farming illustration",
        loader_text: "Preparing smart farming dashboard...",
        brand: "AgriXplain AI",
        nav_home: "Home",
        nav_analysis: "Start Analysis",
        nav_about: "About",
        lang_title: "Select Language",
        theme_title: "Toggle Theme",
        footer_title: "Explainable AI-Based Crop Recommendation System",
        footer_desc: "Interdisciplinary Project focused on smart farming and explainable crop recommendation systems.",
        academic_info: "Academic Info",
        team_line: "Team: Aira, Shankhin, Sumith",
        department_line: "Department: AIML 6",
        college_line: "College: BMSIT",
        hero_pill: "IEEE-Inspired Explainable Decision Support",
        hero_title: "Explainable AI-Based Crop Recommendation System",
        hero_subtitle: "Smart farming support system that recommends crops with understandable reasoning. Built for farmer usability, sustainability, and practical decision-making.",
        hero_btn_start: "Start Analysis",
        hero_btn_explore: "Explore Project",
        features_title: "Platform Features",
        feature_1_t: "AI Crop Recommendation",
        feature_1_d: "Rule-driven recommendation engine based on key agro factors.",
        feature_2_t: "Explainable Results",
        feature_2_d: "Every recommendation clearly explains why the crop is suggested.",
        feature_3_t: "Alternative Crop Suggestions",
        feature_3_d: "Backup options give flexibility for market and weather changes.",
        feature_4_t: "Farmer-Friendly Interface",
        feature_4_d: "Simple, clear language with practical agricultural insights.",
        feature_5_t: "Smart Decision Support",
        feature_5_d: "Input-to-insight workflow with confidence-style visual indicators.",
        feature_6_t: "Sustainable Farming",
        feature_6_d: "Encourages resource-aware and climate-resilient crop planning.",
        unique_title: "Why Our Project Is Unique",
        unique_card_title: "From Black Box to Explainable Support",
        unique_card_text: "Most existing systems output only a crop name. Our system explains the reason behind the recommendation in farmer-friendly language.",
        sdg_title: "SDG Goals Supported",
        sdg_1_t: "🎯 SDG 1: No Poverty",
        sdg_1_d: "Supports better farm planning to improve productivity and income.",
        sdg_2_t: "🍛 SDG 2: Zero Hunger",
        sdg_2_d: "Promotes optimized crop decisions for stable food production.",
        sdg_12_t: "🧾 SDG 12: Responsible Consumption",
        sdg_12_d: "Encourages better use of water, fertilizer, and farm resources.",
        sdg_13_t: "🌍 SDG 13: Climate Action",
        sdg_13_d: "Improves climate-aware planning through environmental factors.",
        benefits_title: "Smart Farming Benefits",
        stat_1: "Farmer clarity score with explainable outputs",
        stat_2: "Major crop options supported",
        stat_3: "Core environmental factors analyzed",
        stat_4: "Rule-based and beginner-friendly logic",
        soil_type: "Soil Type",
        select_soil: "Select Soil Type",
        soil_black: "Black Soil",
        soil_red: "Red Soil",
        soil_sandy: "Sandy Soil",
        soil_clay: "Clay Soil",
        season: "Season",
        select_season: "Select Season",
        season_summer: "Summer",
        season_winter: "Winter",
        season_monsoon: "Monsoon",
        temperature_label: "Temperature (°C):",
        humidity_label: "Humidity (%):",
        rainfall_label: "Rainfall (mm):",
        recommend_title: "Crop Recommendation Form",
        recommend_subtitle: "Enter farm conditions to receive explainable crop suggestions.",
        recommend_button: "Generate Recommendation",
        result_title: "Recommendation Result",
        result_subtitle: "Clear suggestion with explainable factor contribution.",
        result_recommended: "Recommended Crop",
        result_why: "Why this recommendation?",
        result_alternatives: "Alternative Crops",
        result_rank_title: "Suitability Ranking",
        rank: "Rank",
        crop: "Crop",
        score: "Suitability Score",
        result_water: "Water Requirement",
        result_fertilizer: "Fertilizer Suggestion",
        result_climate: "Suitable Climate",
        result_soil: "Soil Compatibility",
        why_crop_title: "Why This Crop?",
        why_crop_subtitle: "Explainability indicators for the final recommendation.",
        download_pdf: "Download PDF Report",
        about_title: "About the Project",
        about_subtitle: "Beginner-friendly explainable smart farming decision support system.",
        about_obj_title: "Project Objective",
        about_obj_text: "To recommend suitable crops based on soil type, temperature, humidity, rainfall, and season using simple rule-based logic.",
        about_problem_title: "Problem Statement",
        about_problem_text: "Farmers often receive technical recommendations without clear explanation. This can reduce trust and adoption in real-world use.",
        about_limit_title: "Existing System Limitations",
        about_limit_text: "Most existing systems behave like black-box models and do not provide understandable outputs for farmers.",
        about_novel_title: "Project Novelty",
        about_novel_text: "Our system provides recommendation + clear reason + alternative options + practical cultivation guidance in one dashboard.",
        about_xai_title: "Explainable AI Concept",
        about_xai_text: "Instead of only predicting, the model explains factor contribution such as rainfall suitability and humidity match.",
        about_ieee_title: "IEEE-Inspired Approach",
        about_ieee_text: "Inspired by research directions in explainable agriculture intelligence and farmer-oriented decision support systems."
    },
    hi: {
        page_title_home: "होम | AgriXplain AI",
        page_title_recommend: "फसल विश्लेषण | AgriXplain AI",
        page_title_result: "अनुशंसा परिणाम | AgriXplain AI",
        page_title_about: "परियोजना के बारे में | AgriXplain AI",
        lang_en: "अंग्रेज़ी",
        lang_hi: "हिंदी",
        lang_kn: "कन्नड़",
        menu_aria: "मेनू टॉगल करें",
        hero_alt: "स्मार्ट खेती चित्रण",
        loader_text: "स्मार्ट फार्मिंग डैशबोर्ड तैयार हो रहा है...",
        brand: "AgriXplain AI",
        nav_home: "होम",
        nav_analysis: "विश्लेषण शुरू करें",
        nav_about: "परियोजना के बारे में",
        lang_title: "भाषा चुनें",
        theme_title: "थीम बदलें",
        footer_title: "व्याख्यात्मक एआई आधारित फसल अनुशंसा प्रणाली",
        footer_desc: "स्मार्ट फार्मिंग और समझने योग्य फसल अनुशंसा प्रणाली पर केंद्रित अंतःविषयक परियोजना।",
        academic_info: "शैक्षणिक जानकारी",
        team_line: "टीम: Aira, Shankhin, Sumith",
        department_line: "विभाग: AIML 6",
        college_line: "कॉलेज: BMSIT",
        hero_pill: "IEEE प्रेरित व्याख्यात्मक निर्णय समर्थन",
        hero_title: "व्याख्यात्मक एआई आधारित फसल अनुशंसा प्रणाली",
        hero_subtitle: "स्मार्ट फार्मिंग सहायता प्रणाली जो स्पष्ट कारणों के साथ फसल सुझाती है।",
        hero_btn_start: "विश्लेषण शुरू करें",
        hero_btn_explore: "परियोजना देखें",
        features_title: "प्लेटफॉर्म विशेषताएँ",
        feature_1_t: "एआई फसल अनुशंसा",
        feature_1_d: "मुख्य कृषि कारकों पर आधारित नियम-चालित अनुशंसा इंजन।",
        feature_2_t: "व्याख्यात्मक परिणाम",
        feature_2_d: "हर अनुशंसा का स्पष्ट कारण दिया जाता है।",
        feature_3_t: "वैकल्पिक फसल सुझाव",
        feature_3_d: "बैकअप विकल्प किसानों को लचीलापन देते हैं।",
        feature_4_t: "किसान-अनुकूल इंटरफ़ेस",
        feature_4_d: "सरल और स्पष्ट भाषा में व्यावहारिक जानकारी।",
        feature_5_t: "स्मार्ट निर्णय समर्थन",
        feature_5_d: "इनपुट से इनसाइट तक स्पष्ट कार्यप्रवाह।",
        feature_6_t: "सतत कृषि",
        feature_6_d: "संसाधन-सचेत और जलवायु-लचीली खेती को बढ़ावा।",
        unique_title: "हमारी परियोजना क्यों अलग है",
        unique_card_title: "ब्लैक बॉक्स से स्पष्ट समर्थन तक",
        unique_card_text: "हमारी प्रणाली किसान-हितैषी भाषा में अनुशंसा का कारण बताती है।",
        sdg_title: "समर्थित SDG लक्ष्य",
        sdg_1_t: "🎯 SDG 1: गरीबी समाप्त",
        sdg_1_d: "बेहतर योजना से आय और उत्पादकता बढ़ाने में मदद।",
        sdg_2_t: "🍛 SDG 2: शून्य भूख",
        sdg_2_d: "स्थिर खाद्य उत्पादन के लिए बेहतर फसल निर्णय।",
        sdg_12_t: "🧾 SDG 12: जिम्मेदार उपभोग",
        sdg_12_d: "जल और उर्वरक का बेहतर उपयोग प्रोत्साहित करता है।",
        sdg_13_t: "🌍 SDG 13: जलवायु कार्रवाई",
        sdg_13_d: "जलवायु-सचेत कृषि योजना में सहायता।",
        benefits_title: "स्मार्ट फार्मिंग लाभ",
        stat_1: "व्याख्यात्मक आउटपुट से किसान स्पष्टता स्कोर",
        stat_2: "समर्थित प्रमुख फसल विकल्प",
        stat_3: "विश्लेषित पर्यावरणीय कारक",
        stat_4: "नियम-आधारित और शुरुआती-अनुकूल लॉजिक",
        soil_type: "मिट्टी का प्रकार",
        select_soil: "मिट्टी का प्रकार चुनें",
        soil_black: "काली मिट्टी",
        soil_red: "लाल मिट्टी",
        soil_sandy: "बलुई मिट्टी",
        soil_clay: "चिकनी मिट्टी",
        season: "मौसम",
        select_season: "मौसम चुनें",
        season_summer: "गर्मी",
        season_winter: "सर्दी",
        season_monsoon: "मानसून",
        temperature_label: "तापमान (°C):",
        humidity_label: "आर्द्रता (%):",
        rainfall_label: "वर्षा (मिमी):",
        recommend_title: "फसल अनुशंसा फॉर्म",
        recommend_subtitle: "समझने योग्य फसल अनुशंसा पाने के लिए खेत की जानकारी दर्ज करें।",
        recommend_button: "अनुशंसा प्राप्त करें",
        result_title: "अनुशंसा परिणाम",
        result_subtitle: "स्पष्ट सुझाव और कारण सहित परिणाम।",
        result_recommended: "अनुशंसित फसल",
        result_why: "यह अनुशंसा क्यों?",
        result_alternatives: "वैकल्पिक फसलें",
        result_rank_title: "उपयुक्तता रैंकिंग",
        rank: "रैंक",
        crop: "फसल",
        score: "उपयुक्तता स्कोर",
        result_water: "पानी की आवश्यकता",
        result_fertilizer: "उर्वरक सुझाव",
        result_climate: "उपयुक्त जलवायु",
        result_soil: "मिट्टी अनुकूलता",
        why_crop_title: "यह फसल क्यों?",
        why_crop_subtitle: "अंतिम अनुशंसा के लिए व्याख्यात्मक संकेतक।",
        download_pdf: "PDF रिपोर्ट डाउनलोड करें",
        about_title: "परियोजना के बारे में",
        about_subtitle: "शुरुआती विद्यार्थियों के लिए व्याख्यात्मक स्मार्ट फार्मिंग निर्णय समर्थन प्रणाली।",
        about_obj_title: "परियोजना उद्देश्य",
        about_obj_text: "सरल नियम-आधारित लॉजिक से उपयुक्त फसल की अनुशंसा करना।",
        about_problem_title: "समस्या विवरण",
        about_problem_text: "किसानों को बिना स्पष्ट कारण के तकनीकी अनुशंसा मिलती है।",
        about_limit_title: "मौजूदा प्रणाली की सीमाएँ",
        about_limit_text: "कई सिस्टम ब्लैक-बॉक्स की तरह काम करते हैं और समझने योग्य आउटपुट नहीं देते।",
        about_novel_title: "परियोजना की नवीनता",
        about_novel_text: "एक ही डैशबोर्ड में अनुशंसा, कारण, विकल्प और व्यावहारिक मार्गदर्शन।",
        about_xai_title: "व्याख्यात्मक एआई अवधारणा",
        about_xai_text: "मॉडल भविष्यवाणी के साथ कारकों का योगदान भी समझाता है।",
        about_ieee_title: "IEEE प्रेरित दृष्टिकोण",
        about_ieee_text: "किसान-उन्मुख निर्णय समर्थन शोध दिशाओं से प्रेरित।"
    },
    kn: {
        loader_text: "ಸ್ಮಾರ್ಟ್ ಫಾರ್ಮಿಂಗ್ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್ ಸಿದ್ಧಗೊಳ್ಳುತ್ತಿದೆ...",
        brand: "AgriXplain AI",
        nav_home: "ಮುಖಪುಟ",
        nav_analysis: "ವಿಶ್ಲೇಷಣೆ ಪ್ರಾರಂಭಿಸಿ",
        nav_about: "ಪ್ರಾಜೆಕ್ಟ್ ಬಗ್ಗೆ",
        lang_title: "ಭಾಷೆ ಆಯ್ಕೆಮಾಡಿ",
        theme_title: "ಥೀಮ್ ಬದಲಿಸಿ",
        footer_title: "ವಿವರಣೆ ನೀಡುವ AI ಆಧಾರಿತ ಬೆಳೆ ಶಿಫಾರಸು ವ್ಯವಸ್ಥೆ",
        footer_desc: "ಸ್ಮಾರ್ಟ್ ಫಾರ್ಮಿಂಗ್ ಮತ್ತು ವಿವರಿಸಬಹುದಾದ ಬೆಳೆ ಶಿಫಾರಸು ವ್ಯವಸ್ಥೆ ಮೇಲೆ ಕೇಂದ್ರೀಕೃತ ಅಂತರಶಾಸ್ತ್ರೀಯ ಯೋಜನೆ.",
        academic_info: "ಶೈಕ್ಷಣಿಕ ಮಾಹಿತಿ",
        team_line: "ತಂಡ: Aira, Shankhin, Sumith",
        department_line: "ವಿಭಾಗ: AIML 6",
        college_line: "ಕಾಲೇಜು: BMSIT",
        hero_pill: "IEEE ಪ್ರೇರಿತ ವಿವರಿಸಬಹುದಾದ ನಿರ್ಧಾರ ಬೆಂಬಲ",
        hero_title: "ವಿವರಿಸಬಹುದಾದ AI ಆಧಾರಿತ ಬೆಳೆ ಶಿಫಾರಸು ವ್ಯವಸ್ಥೆ",
        hero_subtitle: "ಸ್ಪಷ್ಟ ಕಾರಣಗಳೊಂದಿಗೆ ಬೆಳೆ ಶಿಫಾರಸು ಮಾಡುವ ಸ್ಮಾರ್ಟ್ ಫಾರ್ಮಿಂಗ್ ಬೆಂಬಲ ವ್ಯವಸ್ಥೆ.",
        hero_btn_start: "ವಿಶ್ಲೇಷಣೆ ಪ್ರಾರಂಭಿಸಿ",
        hero_btn_explore: "ಯೋಜನೆ ನೋಡಿ",
        features_title: "ಪ್ಲಾಟ್‌ಫಾರ್ಮ್ ವೈಶಿಷ್ಟ್ಯಗಳು",
        feature_1_t: "AI ಬೆಳೆ ಶಿಫಾರಸು",
        feature_1_d: "ಮುಖ್ಯ ಕೃಷಿ ಅಂಶಗಳ ಮೇಲೆ ನಿಯಮ ಆಧಾರಿತ ಶಿಫಾರಸು ಎಂಜಿನ್.",
        feature_2_t: "ವಿವರಿಸಬಹುದಾದ ಫಲಿತಾಂಶಗಳು",
        feature_2_d: "ಪ್ರತಿ ಶಿಫಾರಸಿಗೂ ಸ್ಪಷ್ಟ ಕಾರಣ ನೀಡಲಾಗುತ್ತದೆ.",
        feature_3_t: "ಪರ್ಯಾಯ ಬೆಳೆ ಸೂಚನೆಗಳು",
        feature_3_d: "ಬ್ಯಾಕಪ್ ಆಯ್ಕೆಗಳು ರೈತರಿಗೆ ಲವಚಿಕತೆ ನೀಡುತ್ತವೆ.",
        feature_4_t: "ರೈತ ಸ್ನೇಹಿ ಇಂಟರ್ಫೇಸ್",
        feature_4_d: "ಸರಳ ಮತ್ತು ಸ್ಪಷ್ಟ ಭಾಷೆಯ ಉಪಯುಕ್ತ ಮಾಹಿತಿ.",
        feature_5_t: "ಸ್ಮಾರ್ಟ್ ನಿರ್ಧಾರ ಬೆಂಬಲ",
        feature_5_d: "ಇನ್‌ಪುಟ್‌ನಿಂದ ಒಳನೋಟದವರೆಗಿನ ಸುಲಭ ಕಾರ್ಯಪ್ರವಾಹ.",
        feature_6_t: "ಸ್ಥಿರ ಕೃಷಿ",
        feature_6_d: "ಸಂಪನ್ಮೂಲ ಸ್ನೇಹಿ ಮತ್ತು ಹವಾಮಾನ ಹೊಂದಾಣಿಕೆಯ ಕೃಷಿಗೆ ಬೆಂಬಲ.",
        unique_title: "ನಮ್ಮ ಯೋಜನೆ ವಿಶೇಷವಾದುದು ಏಕೆ?",
        unique_card_title: "ಬ್ಲ್ಯಾಕ್ ಬಾಕ್ಸ್‌ನಿಂದ ವಿವರಿಸಬಹುದಾದ ಬೆಂಬಲದತ್ತ",
        unique_card_text: "ನಮ್ಮ ವ್ಯವಸ್ಥೆ ಶಿಫಾರಸಿನ ಕಾರಣವನ್ನು ರೈತ ಸ್ನೇಹಿ ಭಾಷೆಯಲ್ಲಿ ನೀಡುತ್ತದೆ.",
        sdg_title: "ಬೆಂಬಲಿತ SDG ಗುರಿಗಳು",
        sdg_1_t: "🎯 SDG 1: ದಾರಿದ್ರ್ಯ ನಿವಾರಣೆ",
        sdg_1_d: "ಉತ್ಪಾದಕತೆ ಮತ್ತು ಆದಾಯವನ್ನು ಹೆಚ್ಚಿಸಲು ಸಹಾಯ.",
        sdg_2_t: "🍛 SDG 2: ಹಸಿವು ನಿವಾರಣೆ",
        sdg_2_d: "ಸ್ಥಿರ ಆಹಾರ ಉತ್ಪಾದನೆಗೆ ಉತ್ತಮ ಬೆಳೆ ನಿರ್ಧಾರಗಳು.",
        sdg_12_t: "🧾 SDG 12: ಜವಾಬ್ದಾರಿಯುತ ಬಳಕೆ",
        sdg_12_d: "ನೀರು ಮತ್ತು ಗೊಬ್ಬರದ ಉತ್ತಮ ಬಳಕೆಯನ್ನು ಉತ್ತೇಜಿಸುತ್ತದೆ.",
        sdg_13_t: "🌍 SDG 13: ಹವಾಮಾನ ಕ್ರಮ",
        sdg_13_d: "ಹವಾಮಾನ ಜಾಗೃತ ಕೃಷಿ ಯೋಜನೆಗೆ ಸಹಾಯ.",
        benefits_title: "ಸ್ಮಾರ್ಟ್ ಫಾರ್ಮಿಂಗ್ ಪ್ರಯೋಜನಗಳು",
        stat_1: "ವಿವರಿಸಬಹುದಾದ ಫಲಿತಾಂಶಗಳಿಂದ ರೈತ ಸ್ಪಷ್ಟತೆ ಅಂಕೆ",
        stat_2: "ಬೆಂಬಲಿತ ಪ್ರಮುಖ ಬೆಳೆ ಆಯ್ಕೆಗಳು",
        stat_3: "ವಿಶ್ಲೇಷಿಸಲಾದ ಪರಿಸರ ಅಂಶಗಳು",
        stat_4: "ನಿಯಮ ಆಧಾರಿತ ಮತ್ತು ಆರಂಭಿಕರಿಗೆ ಸುಲಭ ಲಾಜಿಕ್",
        soil_type: "ಮಣ್ಣಿನ ಪ್ರಕಾರ",
        select_soil: "ಮಣ್ಣಿನ ಪ್ರಕಾರ ಆಯ್ಕೆಮಾಡಿ",
        soil_black: "ಕರಿ ಮಣ್ಣು",
        soil_red: "ಕೆಂಪು ಮಣ್ಣು",
        soil_sandy: "ಮರಳು ಮಣ್ಣು",
        soil_clay: "ಜೇಡಿಮಣ್ಣು",
        season: "ಋತು",
        select_season: "ಋತು ಆಯ್ಕೆಮಾಡಿ",
        season_summer: "ಬೇಸಿಗೆ",
        season_winter: "ಚಳಿಗಾಲ",
        season_monsoon: "ಮಳೆಗಾಲ",
        temperature_label: "ತಾಪಮಾನ (°C):",
        humidity_label: "ತೇವಾಂಶ (%):",
        rainfall_label: "ಮಳೆಯ ಪ್ರಮಾಣ (ಮಿಮೀ):",
        recommend_title: "ಬೆಳೆ ಶಿಫಾರಸು ಫಾರ್ಮ್",
        recommend_subtitle: "ವಿವರಣೆಯೊಂದಿಗೆ ಬೆಳೆ ಶಿಫಾರಸು ಪಡೆಯಲು ಕೃಷಿ ಮಾಹಿತಿಯನ್ನು ನಮೂದಿಸಿ.",
        recommend_button: "ಶಿಫಾರಸು ರಚಿಸಿ",
        result_title: "ಶಿಫಾರಸು ಫಲಿತಾಂಶ",
        result_subtitle: "ವಿವರಣೆಯೊಂದಿಗೆ ಸ್ಪಷ್ಟ ಸಲಹೆ.",
        result_recommended: "ಶಿಫಾರಸಾದ ಬೆಳೆ",
        result_why: "ಈ ಶಿಫಾರಸು ಯಾಕೆ?",
        result_alternatives: "ಪರ್ಯಾಯ ಬೆಳೆಗಳು",
        result_rank_title: "ಹೊಂದಾಣಿಕೆ ಕ್ರಮಾಂಕ",
        rank: "ರ್ಯಾಂಕ್",
        crop: "ಬೆಳೆ",
        score: "ಹೊಂದಾಣಿಕೆ ಅಂಕೆ",
        result_water: "ನೀರಿನ ಅವಶ್ಯಕತೆ",
        result_fertilizer: "ರಸಗೊಬ್ಬರ ಸಲಹೆ",
        result_climate: "ಸೂಕ್ತ ಹವಾಮಾನ",
        result_soil: "ಮಣ್ಣಿನ ಹೊಂದಾಣಿಕೆ",
        why_crop_title: "ಈ ಬೆಳೆ ಯಾಕೆ?",
        why_crop_subtitle: "ಅಂತಿಮ ಶಿಫಾರಸಿಗಾಗಿ ವಿವರಣಾತ್ಮಕ ಸೂಚಕಗಳು.",
        download_pdf: "PDF ವರದಿ ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ",
        about_title: "ಯೋಜನೆ ಕುರಿತು",
        about_subtitle: "ಆರಂಭಿಕ ವಿದ್ಯಾರ್ಥಿಗಳಿಗೆ ಸೂಕ್ತವಾದ ವಿವರಿಸಬಹುದಾದ ಸ್ಮಾರ್ಟ್ ಫಾರ್ಮಿಂಗ್ ನಿರ್ಧಾರ ಬೆಂಬಲ ವ್ಯವಸ್ಥೆ.",
        about_obj_title: "ಯೋಜನೆ ಉದ್ದೇಶ",
        about_obj_text: "ಸರಳ ನಿಯಮ ಆಧಾರಿತ ತರ್ಕದಿಂದ ಸೂಕ್ತ ಬೆಳೆ ಶಿಫಾರಸು ಮಾಡುವುದು.",
        about_problem_title: "ಸಮಸ್ಯಾ ವಿವರಣೆ",
        about_problem_text: "ರೈತರಿಗೆ ಸ್ಪಷ್ಟ ಕಾರಣವಿಲ್ಲದೆ ತಾಂತ್ರಿಕ ಶಿಫಾರಸುಗಳು ಸಿಗುತ್ತವೆ.",
        about_limit_title: "ಪ್ರಸ್ತುತ ವ್ಯವಸ್ಥೆಗಳ ಮಿತಿಗಳು",
        about_limit_text: "ಬಹುತೇಕ ವ್ಯವಸ್ಥೆಗಳು ಬ್ಲ್ಯಾಕ್-ಬಾಕ್ಸ್ ಮಾದರಿಯಂತೆ ಕೆಲಸ ಮಾಡುತ್ತವೆ.",
        about_novel_title: "ಯೋಜನೆಯ ನವೀನತೆ",
        about_novel_text: "ಒಂದು ಡ್ಯಾಶ್‌ಬೋರ್ಡ್‌ನಲ್ಲಿ ಶಿಫಾರಸು, ಕಾರಣ, ಪರ್ಯಾಯಗಳು ಮತ್ತು ಮಾರ್ಗದರ್ಶನ.",
        about_xai_title: "Explainable AI ಪರಿಕಲ್ಪನೆ",
        about_xai_text: "ಮಾದರಿ ಭವಿಷ್ಯವಾಣಿಯ ಜೊತೆಗೆ ಕಾರಣಕಾರಿ ಅಂಶಗಳನ್ನು ವಿವರಿಸುತ್ತದೆ.",
        about_ieee_title: "IEEE ಪ್ರೇರಿತ ದೃಷ್ಟಿಕೋನ",
        about_ieee_text: "ರೈತ ಕೇಂದ್ರಿತ ನಿರ್ಧಾರ ಬೆಂಬಲ ಸಂಶೋಧನೆಯಿಂದ ಪ್ರೇರಿತ."
    }
};

let currentLang = "en";

function dictFor(lang) {
    return translations[lang] || translations.en;
}

function applyLanguage(lang) {
    const dict = dictFor(lang);
    document.documentElement.lang = lang;

    document.querySelectorAll("[data-i18n]").forEach((node) => {
        const key = node.dataset.i18n;
        if (dict[key]) node.textContent = dict[key];
    });

    document.querySelectorAll("[data-i18n-title]").forEach((node) => {
        const key = node.dataset.i18nTitle;
        if (dict[key]) node.title = dict[key];
    });

    document.querySelectorAll("[data-i18n-aria]").forEach((node) => {
        const key = node.dataset.i18nAria;
        if (dict[key]) node.setAttribute("aria-label", dict[key]);
    });

    document.querySelectorAll("[data-i18n-alt]").forEach((node) => {
        const key = node.dataset.i18nAlt;
        if (dict[key]) node.setAttribute("alt", dict[key]);
    });

    const page = document.body.dataset.page;
    if (page && dict[`page_title_${page}`]) {
        document.title = dict[`page_title_${page}`];
    }

    const langSelect = document.getElementById("language-select");
    if (langSelect) {
        langSelect.querySelectorAll("option").forEach((opt) => {
            const key = `lang_${opt.value}`;
            if (dict[key]) opt.textContent = dict[key];
        });
    }
}

function applyResultLanguage(lang) {
    const dataNode = document.getElementById("result-translations");
    if (!dataNode) return;

    const allData = JSON.parse(dataNode.textContent);
    const selected = allData[lang] || allData.en;
    if (!selected) return;

    const cropName = document.getElementById("result-crop-name");
    const inputContext = document.getElementById("result-input-context");
    const waterNode = document.getElementById("result-water");
    const fertilizerNode = document.getElementById("result-fertilizer");
    const climateNode = document.getElementById("result-climate");
    const soilNode = document.getElementById("result-soil");
    const reasonList = document.querySelector(".reason-list");
    const altList = document.getElementById("result-alternatives");
    const metricTitles = document.querySelectorAll(".metric-title");
    const metricNotes = document.querySelectorAll(".metric-note");
    const barLabelNames = document.querySelectorAll(".bar-label-name");
    const rankRows = document.querySelectorAll(".rank-table tbody tr");

    if (cropName) cropName.textContent = selected.crop_name;
    if (inputContext) inputContext.textContent = selected.input_context;
    if (waterNode) waterNode.textContent = selected.water;
    if (fertilizerNode) fertilizerNode.textContent = selected.fertilizer;
    if (climateNode) climateNode.textContent = selected.climate;
    if (soilNode) soilNode.textContent = selected.soil_compatibility;

    if (reasonList) {
        reasonList.innerHTML = "";
        selected.explanation.forEach((line) => {
            const li = document.createElement("li");
            li.className = "result-reason-item";
            li.textContent = line;
            reasonList.appendChild(li);
        });
    }

    if (altList) {
        altList.innerHTML = "";
        selected.alternatives.forEach((crop) => {
            const li = document.createElement("li");
            li.innerHTML = `✅ <span class="result-alt-item">${crop}</span>`;
            altList.appendChild(li);
        });
    }

    if (rankRows.length && selected.ranking) {
        rankRows.forEach((row, idx) => {
            const rowData = selected.ranking[idx];
            if (!rowData) return;
            const cells = row.querySelectorAll("td");
            if (cells[1]) cells[1].textContent = rowData.crop;
            if (cells[2]) cells[2].textContent = `${rowData.score}%`;
        });
    }

    if (selected.explainability_details) {
        selected.explainability_details.forEach((metric, index) => {
            if (metricTitles[index]) metricTitles[index].textContent = metric.label;
            if (metricNotes[index]) metricNotes[index].textContent = metric.comment;
            if (barLabelNames[index]) barLabelNames[index].textContent = metric.label;
        });
    }

    // Keep PDF hidden values in sync with selected language text.
    const pdfCrop = document.getElementById("pdf-crop");
    const pdfWater = document.getElementById("pdf-water");
    const pdfFertilizer = document.getElementById("pdf-fertilizer");
    const pdfReasons = document.getElementById("pdf-reasons");
    const pdfAlternatives = document.getElementById("pdf-alternatives");
    const pdfLang = document.getElementById("pdf-lang");
    const pdfClimate = document.getElementById("pdf-climate");
    const pdfSoilCompat = document.querySelector("input[name='soil_compatibility']");
    const pdfExplainRows = document.getElementById("pdf-explain-rows");
    const pdfRankingRows = document.getElementById("pdf-ranking-rows");
    const pdfAltDetails = document.getElementById("pdf-alternative-details");
    const pdfBestSummary = document.getElementById("pdf-best-summary");

    if (pdfCrop) pdfCrop.value = selected.crop_name;
    if (pdfWater) pdfWater.value = selected.water;
    if (pdfFertilizer) pdfFertilizer.value = selected.fertilizer;
    if (pdfClimate) pdfClimate.value = selected.climate;
    if (pdfSoilCompat) pdfSoilCompat.value = selected.soil_compatibility;
    if (pdfReasons) pdfReasons.value = selected.explanation.join(" | ");
    if (pdfAlternatives) pdfAlternatives.value = selected.alternatives.join(", ");
    if (pdfLang) pdfLang.value = lang;

    if (pdfExplainRows && selected.explainability_details) {
        pdfExplainRows.value = selected.explainability_details
            .map((m) => `${m.label}~${m.value}~${m.comment}`)
            .join("|");
    }
    if (pdfRankingRows && selected.ranking) {
        pdfRankingRows.value = selected.ranking
            .slice(0, 3)
            .map((row) => `${row.rank}~${row.crop}~${row.score}`)
            .join("|");
    }
    if (pdfAltDetails && selected.alternative_details) {
        pdfAltDetails.value = selected.alternative_details
            .map((alt) => `${alt.crop}~${alt.score}~${alt.note}`)
            .join("|");
    }
    if (pdfBestSummary && selected.recommendation_summary) {
        pdfBestSummary.value = selected.recommendation_summary;
    }
}

if (languageSelect) {
    const saved = localStorage.getItem("agrixplain_lang") || "en";
    currentLang = saved;
    languageSelect.value = currentLang;
    applyLanguage(currentLang);
    applyResultLanguage(currentLang);

    languageSelect.addEventListener("change", (event) => {
        currentLang = event.target.value;
        localStorage.setItem("agrixplain_lang", currentLang);
        applyLanguage(currentLang);
        applyResultLanguage(currentLang);
    });
} else {
    applyResultLanguage("en");
}

// Connect range sliders with live numeric labels on form page.
function linkRangeValue(rangeId, valueId) {
    const range = document.getElementById(rangeId);
    const value = document.getElementById(valueId);
    if (!range || !value) return;
    value.textContent = range.value;
    range.addEventListener("input", () => {
        value.textContent = range.value;
    });
}

linkRangeValue("temperature", "temp-val");
linkRangeValue("humidity", "hum-val");
linkRangeValue("rainfall", "rain-val");

// Animated counters on home page statistics section.
document.querySelectorAll(".count").forEach((counter) => {
    const target = Number(counter.dataset.target || "0");
    let current = 0;
    const step = Math.max(1, Math.floor(target / 40));

    const tick = () => {
        current += step;
        if (current >= target) {
            counter.textContent = target;
            return;
        }
        counter.textContent = current;
        requestAnimationFrame(tick);
    };
    tick();
});
