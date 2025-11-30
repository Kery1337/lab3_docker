# -*- coding: utf-8 -*-
import json
import os
import importlib
from typing import Tuple


def read_lims(text: str, max_chars: int, max_words: int, max_sent: int) -> str:
    """Обрізає текст за першою виконаною умовою."""
    if max_chars > 0 and len(text) > max_chars:
        text = text[:max_chars]
    if max_words > 0:
        words = text.split()
        if len(words) > max_words:
            text = " ".join(words[:max_words])
    if max_sent > 0:
        # Дуже проста сегментація за крапкою/знаком оклику/питання
        import re
        sents = re.split(r'(?<=[\.\!\?])\s+', text)
        if len(sents) > max_sent:
            text = " ".join(sents[:max_sent])
    return text


def main():
    with open("config.json", "r", encoding="utf-8") as f:
        cfg = json.load(f)

    in_file = cfg["input_file"]
    dest = cfg["dest_lang"]
    # 'trpkg.gtrans_mod' | 'trpkg.deep_mod' | 'trpkg.deep_lang_mod'
    module = cfg["module"]
    output = cfg.get("output", "screen")  # 'screen' | 'file'
    max_chars = int(cfg.get("max_chars", 0))
    max_words = int(cfg.get("max_words", 0))
    max_sent = int(cfg.get("max_sentences", 0))

    if not os.path.exists(in_file):
        print(f"Файл не знайдено: {in_file}")
        return

    size = os.path.getsize(in_file)
    with open(in_file, "r", encoding="utf-8") as f:
        text = f.read()

    words = len(text.split())
    import re
    sents = len([s for s in re.split(r'(?<=[\.\!\?])\s+', text) if s.strip()])

    # Мова тексту (за модулем, якщо є LangDetect)
    mod = importlib.import_module(module)
    lang_info = getattr(mod, "LangDetect", lambda t,
                        set="lang": "N/A")(text[:1000], "lang")

    print(f"Файл: {in_file}")
    print(f"Розмір: {size} байт")
    print(f"Символів: {len(text)}")
    print(f"Слів: {words}")
    print(f"Речень: {sents}")
    print(f"Мова тексту: {lang_info}")

    # Читання до спрацювання лімітів
    part = read_lims(text, max_chars, max_words, max_sent)

    # Переклад
    translated = getattr(mod, "TransLate")(part, "auto", dest)

    if output == "screen":
        print(f"\nМодуль: {module}")
        print(f"Мова призначення: {dest}")
        print("\n=== Перекладений текст ===\n")
        print(translated)
    else:
        # збереження у файл: <ім'я>.<код>.txt
        base, ext = os.path.splitext(in_file)
        out_name = f"{base}.{dest}.txt"
        with open(out_name, "w", encoding="utf-8") as f:
            f.write(translated)
        print("Ok")


if __name__ == "__main__":
    main()
