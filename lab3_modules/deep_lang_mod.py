# -*- coding: utf-8 -*-
from typing import Optional
from deep_translator import GoogleTranslator
from langdetect import detect, DetectorFactory
DetectorFactory.seed = 0  # стабільність

_SUPP = GoogleTranslator().get_supported_languages(as_dict=True)
_NAME2CODE = {k.lower(): v for k, v in _SUPP.items()}
_CODE2NAME = {v: k for k, v in _NAME2CODE.items()}
_NAME2CODE.update({
    "українська": "uk", "англійська": "en", "німецька": "de", "французька": "fr",
    "іспанська": "es", "італійська": "it", "польська": "pl", "російська": "ru",
    "арабська": "ar", "вірменська": "hy", "албанська": "sq", "амхарська": "am",
    "африкаанс": "af",
})


def _norm(lang: str) -> str:
    if lang.lower() == "auto":
        return "auto"
    if len(lang) in (2, 3) and lang.lower() in _CODE2NAME:
        return lang.lower()
    if lang.lower() in _NAME2CODE:
        return _NAME2CODE[lang.lower()]
    raise ValueError(f"Невідома мова: {lang}")


def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        src = _norm(scr)
        dst = _norm(dest)
        return GoogleTranslator(source=src, target=dst).translate(text)
    except Exception as e:
        return f"Помилка перекладу: {e}"


def LangDetect(text: str, set: str = "all") -> str:
    try:
        lang = detect(text)
        # langdetect не повертає confidence — поставимо N/A
        if set == "lang":
            return lang
        if set == "confidence":
            return "N/A"
        return f"{lang} N/A"
    except Exception as e:
        return f"Помилка визначення мови: {e}"


def CodeLang(lang: str) -> str:
    try:
        l = lang.strip()
        if len(l) in (2, 3) and l.lower() in _CODE2NAME:
            return _CODE2NAME[l.lower()].capitalize()
        if l.lower() in _NAME2CODE:
            return _NAME2CODE[l.lower()]
        raise ValueError
    except Exception:
        return f"Помилка: не вдалося інтерпретувати '{lang}'"


def LanguageList(out: str = "screen", text: Optional[str] = None) -> str:
    try:
        rows = []
        codes_sorted = sorted(_CODE2NAME.keys(), key=lambda c: _CODE2NAME[c])
        for i, code in enumerate(codes_sorted, start=1):
            name = _CODE2NAME[code].capitalize()
            translated = ""
            if text:
                try:
                    translated = GoogleTranslator(
                        source="auto", target=code).translate(text)
                except Exception:
                    translated = "(error)"
            rows.append((i, name, code, translated))

        if out == "file":
            with open("languages.txt", "w", encoding="utf-8") as f:
                header = f"{'N':<4}{'Language':<22}{'ISO-639 code':<12}"
                if text:
                    header += "Text"
                f.write(header + "\n")
                f.write("-" * 80 + "\n")
                for n, name, code, t in rows:
                    line = f"{n:<4}{name:<22}{code:<12}{t if text else ''}"
                    f.write(line + "\n")
            return "Ok"

        print(f"{'N':<4}{'Language':<22}{'ISO-639 code':<12}{'Text' if text else ''}")
        print("-" * 80)
        for n, name, code, t in rows:
            line = f"{n:<4}{name:<22}{code:<12}{t if text else ''}"
            print(line)
        return "Ok"
    except Exception as e:
        return f"Помилка: {e}"
