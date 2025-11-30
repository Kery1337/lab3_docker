# -*- coding: utf-8 -*-
from lab3_modules import deep_mod as M

print("=== deep_mod (deep_translator) ===")
print("TransLate:", M.TransLate("Добрий день", "uk", "af"))
print("LangDetect:", M.LangDetect("Diten e mire", "all"))
print("CodeLang('англійська'):", M.CodeLang("англійська"))
print("LanguageList(screen,'Добрий день') ->")
print(M.LanguageList("screen", "Добрий день"))
