# -*- coding: utf-8 -*-
from typing import Optional, Tuple
from googletrans import Translator, LANGUAGES

_translator = Translator()
# LANGUAGES: код -> назва англійською (e.g., 'uk': 'ukrainian')
_CODE2NAME = {code: name for code, name in LANGUAGES.items()}
# Створимо зворотну мапу з урахуванням кількох варіантів написання
_NAME2CODE = {name.lower(): code for code, name in _CODE2NAME.items()}
# Додамо найчастіші українські назви мов
_EXTRA = {
    "українська": "uk", "українська мова": "uk",
    "англійська": "en", "німецька": "de", "французька": "fr",
    "іспанська": "es", "італійська": "it", "польська": "pl",
    "російська": "ru", "арабська": "ar", "вірменська": "hy",
    "албанська": "sq", "амхарська": "am", "африкаанс": "af",
}
_NAME2CODE.update(_EXTRA)


def _normalize_lang(lang: str) -> str:
    if lang is None:
        raise ValueError("Мова не задана")
    lang = lang.strip()
    if lang.lower() == "auto":
        return "auto"
    if len(lang) in (2, 3) and lang.lower() in _CODE2NAME:
        return lang.lower()
    key = lang.lower()
    if key in _NAME2CODE:
        return _NAME2CODE[key]
    # Спробуємо ще англ. назви, якщо дали з великої
    if key in _NAME2CODE:
        return _NAME2CODE[key]
    raise ValueError(f"Невідома мова: {lang}")


def TransLate(text: str, scr: str, dest: str) -> str:
    """Переклад тексту googletrans."""
    try:
        src_code = _normalize_lang(scr)
        dest_code = _normalize_lang(dest)
        result = _translator.translate(text, src=src_code, dest=dest_code)
        return result.text
    except Exception as e:
        return f"Помилка перекладу: {e}"


def LangDetect(text: str, set: str = "all") -> str:
    """Визначення мови та впевненості."""
    try:
        det = _translator.detect(text)
        lang, conf = det.lang, getattr(det, "confidence", None)
        if set == "lang":
            return lang
        if set == "confidence":
            return f"{conf:.3f}" if conf is not None else "N/A"
        return f"{lang} {conf:.3f}" if conf is not None else f"{lang} N/A"
    except Exception as e:
        return f"Помилка визначення мови: {e}"


def CodeLang(lang: str) -> str:
    """Код ⇄ назва (англ.)"""
    try:
        if not lang:
            raise ValueError("Порожнє значення")
        l = lang.strip()
        if len(l) in (2, 3) and l.lower() in _CODE2NAME:
            return _CODE2NAME[l.lower()]
        code = _NAME2CODE.get(l.lower())
        if code:
            return code
        raise ValueError
    except Exception:
        return f"Помилка: не вдалося інтерпретувати '{lang}'"


def LanguageList(out: str = "screen", text: Optional[str] = None) -> str:
    """Друк таблиці всіх мов і, за бажання, перекладеного тексту."""
    try:
        rows = []
        codes_sorted = sorted(_CODE2NAME.keys(), key=lambda c: _CODE2NAME[c])
        for i, code in enumerate(codes_sorted, start=1):
            name = _CODE2NAME[code].capitalize()
            translated = ""
            if text:
                try:
                    translated = _translator.translate(
                        text, src="auto", dest=code).text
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
                    line = f"{n:<4}{name:<22}{code:<12}"
                    if text:
                        line += t
                    f.write(line + "\n")
            return "Ok"

        # screen
        print(f"{'N':<4}{'Language':<22}{'ISO-639 code':<12}{'Text' if text else ''}")
        print("-" * 80)
        for n, name, code, t in rows[:]:  # виведе все; для демо можна обмежити
            line = f"{n:<4}{name:<22}{code:<12}"
            if text:
                line += t
            print(line)
        return "Ok"
    except Exception as e:
        return f"Помилка: {e}"
