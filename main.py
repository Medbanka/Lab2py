from googletrans import Translator, LANGUAGES
from googletrans.models import Detected

translator = Translator()

def CodeLang(lang: str) -> str:
    """
    Якщо lang — назва мови → повертає код
    Якщо lang — код → повертає назву
    """
    if not isinstance(lang, str):
        return "Error: invalid language parameter"

    lang_clean = lang.strip().lower()

    if lang_clean in LANGUAGES:
        return LANGUAGES[lang_clean].capitalize()

    for code, name in LANGUAGES.items():
        if name.lower() == lang_clean:
            return code

    return "Error: language not found"

def LangDetect(txt: str):
    """
    Повертає мову тексту та confidence
    """
    if not txt:
        return "Error: empty text"

    try:
        detected = translator.detect(txt)
        return Detected(lang=detected.lang, confidence=detected.confidence)
    except Exception as e:
        return f"Error: {e}"

def TransLate(text: str, lang: str) -> str:
    """
    Переклад тексту на задану мову
    """
    if not text:
        return "Error: empty text"

    try:
        target_lang = CodeLang(lang)

        if target_lang.startswith("Error"):
            return target_lang

        if len(target_lang) > 2:
            target_lang = lang.lower()

        result = translator.translate(text, dest=target_lang)
        return result.text

    except Exception as e:
        return f"Translation error: {e}"

if __name__ == "__main__":
    txt = "Доброго дня. Як справи?"
    lang = "en"

    print(txt)
    print(LangDetect(txt))
    print(TransLate(txt, lang))
    print(CodeLang("En"))
    print(CodeLang("English"))
