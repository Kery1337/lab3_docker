# -*- coding: utf-8 -*-
from lab3_modules import deep_lang_mod as M

print("=== deep_lang_mod (deep_translator + langdetect) ===")
print("TransLate:", M.TransLate("Добрий день", "uk", "pl"))
print("LangDetect:", M.LangDetect("Dzień dobry", "all"))
print("CodeLang('hy'):", M.CodeLang("hy"))
print("LanguageList(screen,'Добрий день') ->")
print(M.LanguageList("screen", "Добрий день"))
