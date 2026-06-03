from flask import Flask, render_template, request, jsonify, session
from deep_translator import GoogleTranslator
from langdetect import detect, LangDetectException
import json

app = Flask(__name__)
app.secret_key = "translator-secret-2024"

# All supported languages
LANGUAGES = {
    "af": "Afrikaans", "sq": "Albanian", "am": "Amharic", "ar": "Arabic",
    "hy": "Armenian", "az": "Azerbaijani", "eu": "Basque", "be": "Belarusian",
    "bn": "Bengali", "bs": "Bosnian", "bg": "Bulgarian", "ca": "Catalan",
    "ceb": "Cebuano", "zh-CN": "Chinese (Simplified)", "zh-TW": "Chinese (Traditional)",
    "co": "Corsican", "hr": "Croatian", "cs": "Czech", "da": "Danish",
    "nl": "Dutch", "en": "English", "eo": "Esperanto", "et": "Estonian",
    "fi": "Finnish", "fr": "French", "fy": "Frisian", "gl": "Galician",
    "ka": "Georgian", "de": "German", "el": "Greek", "gu": "Gujarati",
    "ht": "Haitian Creole", "ha": "Hausa", "haw": "Hawaiian", "he": "Hebrew",
    "hi": "Hindi", "hmn": "Hmong", "hu": "Hungarian", "is": "Icelandic",
    "ig": "Igbo", "id": "Indonesian", "ga": "Irish", "it": "Italian",
    "ja": "Japanese", "jv": "Javanese", "kn": "Kannada", "kk": "Kazakh",
    "km": "Khmer", "rw": "Kinyarwanda", "ko": "Korean", "ku": "Kurdish",
    "ky": "Kyrgyz", "lo": "Lao", "la": "Latin", "lv": "Latvian",
    "lt": "Lithuanian", "lb": "Luxembourgish", "mk": "Macedonian",
    "mg": "Malagasy", "ms": "Malay", "ml": "Malayalam", "mt": "Maltese",
    "mi": "Maori", "mr": "Marathi", "mn": "Mongolian", "my": "Myanmar (Burmese)",
    "ne": "Nepali", "no": "Norwegian", "ny": "Nyanja (Chichewa)", "or": "Odia (Oriya)",
    "ps": "Pashto", "fa": "Persian", "pl": "Polish", "pt": "Portuguese",
    "pa": "Punjabi", "ro": "Romanian", "ru": "Russian", "sm": "Samoan",
    "gd": "Scots Gaelic", "sr": "Serbian", "st": "Sesotho", "sn": "Shona",
    "sd": "Sindhi", "si": "Sinhala", "sk": "Slovak", "sl": "Slovenian",
    "so": "Somali", "es": "Spanish", "su": "Sundanese", "sw": "Swahili",
    "sv": "Swedish", "tl": "Tagalog (Filipino)", "tg": "Tajik", "ta": "Tamil",
    "tt": "Tatar", "te": "Telugu", "th": "Thai", "tr": "Turkish",
    "tk": "Turkmen", "uk": "Ukrainian", "ur": "Urdu", "ug": "Uyghur",
    "uz": "Uzbek", "vi": "Vietnamese", "cy": "Welsh", "xh": "Xhosa",
    "yi": "Yiddish", "yo": "Yoruba", "zu": "Zulu"
}

# Popular languages shown first in UI
POPULAR = ["en", "hi", "ta", "te", "fr", "de", "es", "ja", "ko", "zh-CN", "ar", "ru", "pt", "it"]


@app.route("/")
def index():
    if "history" not in session:
        session["history"] = []
    return render_template("index.html", languages=LANGUAGES, popular=POPULAR)


@app.route("/translate", methods=["POST"])
def translate():
    data = request.get_json()
    text = data.get("text", "").strip()
    source = data.get("source", "auto")
    target = data.get("target", "en")

    if not text:
        return jsonify({"error": "No text provided"}), 400
    if len(text) > 5000:
        return jsonify({"error": "Text too long. Max 5000 characters."}), 400

    try:
        # Auto-detect language
        detected_lang = "auto"
        detected_name = "Auto-detected"
        if source == "auto":
            try:
                detected_lang = detect(text)
                detected_name = LANGUAGES.get(detected_lang, detected_lang.upper())
            except LangDetectException:
                detected_lang = "auto"

        src = detected_lang if source == "auto" else source

        # Translate
        translator = GoogleTranslator(source=src if src != "auto" else "auto", target=target)
        translated = translator.translate(text)

        # Word count
        word_count = len(text.split())
        char_count = len(text)

        # Save to session history (last 10)
        history_entry = {
            "source_text": text[:80] + ("..." if len(text) > 80 else ""),
            "translated_text": translated[:80] + ("..." if len(translated) > 80 else ""),
            "from": detected_name if source == "auto" else LANGUAGES.get(source, source),
            "to": LANGUAGES.get(target, target),
            "from_code": src,
            "to_code": target
        }
        hist = session.get("history", [])
        hist.insert(0, history_entry)
        session["history"] = hist[:10]
        session.modified = True

        return jsonify({
            "translated": translated,
            "detected_lang": detected_lang,
            "detected_name": detected_name,
            "word_count": word_count,
            "char_count": char_count,
            "target_name": LANGUAGES.get(target, target)
        })

    except Exception as e:
        return jsonify({"error": f"Translation failed: {str(e)}"}), 500


@app.route("/detect", methods=["POST"])
def detect_lang():
    data = request.get_json()
    text = data.get("text", "").strip()
    if not text or len(text) < 3:
        return jsonify({"lang": "auto", "name": "Type more text..."})
    try:
        lang = detect(text)
        name = LANGUAGES.get(lang, lang.upper())
        return jsonify({"lang": lang, "name": name})
    except Exception:
        return jsonify({"lang": "auto", "name": "Unknown"})


@app.route("/history", methods=["GET"])
def get_history():
    return jsonify(session.get("history", []))


@app.route("/clear-history", methods=["POST"])
def clear_history():
    session["history"] = []
    return jsonify({"status": "cleared"})


@app.route("/languages", methods=["GET"])
def get_languages():
    return jsonify(LANGUAGES)


if __name__ == "__main__":
    app.run(debug=True)
