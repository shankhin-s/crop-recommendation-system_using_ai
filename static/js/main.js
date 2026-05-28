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
        nav_home: "Home",
        nav_analysis: "Start Analysis",
        nav_about: "About",
        footer_title: "Explainable AI-Based Crop Recommendation System",
        footer_desc: "Interdisciplinary Project focused on smart farming and explainable crop recommendation systems.",
        recommend_title: "Crop Recommendation Form",
        recommend_subtitle: "Enter farm conditions to receive explainable crop suggestions.",
        recommend_button: "Generate Recommendation",
        result_title: "Recommendation Result",
        result_subtitle: "Clear suggestion with explainable factor contribution.",
        result_recommended: "Recommended Crop",
        result_why: "Why this recommendation?",
        result_alternatives: "Alternative Crops",
        result_water: "Water Requirement",
        result_fertilizer: "Fertilizer Suggestion",
        result_climate: "Suitable Climate",
        result_soil: "Soil Compatibility"
    },
    hi: {
        nav_home: "होम",
        nav_analysis: "विश्लेषण शुरू करें",
        nav_about: "परियोजना के बारे में",
        footer_title: "Explainable AI-Based Crop Recommendation System",
        footer_desc: "स्मार्ट फार्मिंग और समझने योग्य फसल अनुशंसा प्रणाली पर केंद्रित अंतःविषयक परियोजना।",
        recommend_title: "फसल अनुशंसा फॉर्म",
        recommend_subtitle: "समझने योग्य फसल अनुशंसा पाने के लिए खेत की जानकारी दर्ज करें।",
        recommend_button: "अनुशंसा प्राप्त करें",
        result_title: "अनुशंसा परिणाम",
        result_subtitle: "स्पष्ट सुझाव और कारण सहित परिणाम।",
        result_recommended: "अनुशंसित फसल",
        result_why: "यह अनुशंसा क्यों?",
        result_alternatives: "वैकल्पिक फसलें",
        result_water: "पानी की आवश्यकता",
        result_fertilizer: "उर्वरक सुझाव",
        result_climate: "उपयुक्त जलवायु",
        result_soil: "मिट्टी अनुकूलता"
    },
    kn: {
        nav_home: "ಮುಖಪುಟ",
        nav_analysis: "ವಿಶ್ಲೇಷಣೆ ಪ್ರಾರಂಭಿಸಿ",
        nav_about: "ಪ್ರಾಜೆಕ್ಟ್ ಬಗ್ಗೆ",
        footer_title: "ವಿವರಣೆ ನೀಡುವ AI ಆಧಾರಿತ ಬೆಳೆ ಶಿಫಾರಸು ವ್ಯವಸ್ಥೆ",
        footer_desc: "ಸ್ಮಾರ್ಟ್ ಫಾರ್ಮಿಂಗ್ ಮತ್ತು ವಿವರಿಸಬಹುದಾದ ಬೆಳೆ ಶಿಫಾರಸು ವ್ಯವಸ್ಥೆ ಮೇಲೆ ಕೇಂದ್ರೀಕೃತ ಅಂತರಶಾಸ್ತ್ರೀಯ ಯೋಜನೆ.",
        recommend_title: "ಬೆಳೆ ಶಿಫಾರಸು ಫಾರ್ಮ್",
        recommend_subtitle: "ವಿವರಣೆಯೊಂದಿಗೆ ಬೆಳೆ ಶಿಫಾರಸು ಪಡೆಯಲು ಕೃಷಿ ಮಾಹಿತಿಯನ್ನು ನಮೂದಿಸಿ.",
        recommend_button: "ಶಿಫಾರಸು ರಚಿಸಿ",
        result_title: "ಶಿಫಾರಸು ಫಲಿತಾಂಶ",
        result_subtitle: "ವಿವರಣೆಯೊಂದಿಗೆ ಸ್ಪಷ್ಟ ಸಲಹೆ.",
        result_recommended: "ಶಿಫಾರಸಾದ ಬೆಳೆ",
        result_why: "ಈ ಶಿಫಾರಸು ಯಾಕೆ?",
        result_alternatives: "ಪರ್ಯಾಯ ಬೆಳೆಗಳು",
        result_water: "ನೀರಿನ ಅವಶ್ಯಕತೆ",
        result_fertilizer: "ರಸಗೊಬ್ಬರ ಸಲಹೆ",
        result_climate: "ಸೂಕ್ತ ಹವಾಮಾನ",
        result_soil: "ಮಣ್ಣಿನ ಹೊಂದಾಣಿಕೆ"
    }
};

let currentLang = "en";
function applyLanguage(lang) {
    document.querySelectorAll("[data-i18n]").forEach((node) => {
        const key = node.dataset.i18n;
        if (translations[lang] && translations[lang][key]) {
            node.textContent = translations[lang][key];
        }
    });
}

function applyResultLanguage(lang) {
    const dataNode = document.getElementById("result-translations");
    if (!dataNode) return;

    const allData = JSON.parse(dataNode.textContent);
    const selected = allData[lang] || allData.en;
    if (!selected) return;

    const cropName = document.getElementById("result-crop-name");
    const waterNode = document.getElementById("result-water");
    const fertilizerNode = document.getElementById("result-fertilizer");
    const reasonList = document.querySelector(".reason-list");
    const altList = document.getElementById("result-alternatives");

    if (cropName) cropName.textContent = selected.crop_name;
    if (waterNode) waterNode.textContent = selected.water;
    if (fertilizerNode) fertilizerNode.textContent = selected.fertilizer;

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

    // Keep PDF hidden values in sync with selected language text.
    const pdfCrop = document.getElementById("pdf-crop");
    const pdfWater = document.getElementById("pdf-water");
    const pdfFertilizer = document.getElementById("pdf-fertilizer");
    const pdfReasons = document.getElementById("pdf-reasons");
    const pdfAlternatives = document.getElementById("pdf-alternatives");
    if (pdfCrop) pdfCrop.value = selected.crop_name;
    if (pdfWater) pdfWater.value = selected.water;
    if (pdfFertilizer) pdfFertilizer.value = selected.fertilizer;
    if (pdfReasons) pdfReasons.value = selected.explanation.join(" | ");
    if (pdfAlternatives) pdfAlternatives.value = selected.alternatives.join(", ");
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
