# -*- coding: utf-8 -*-
from lab3_modules import gtrans_mod as M

print("=== gtrans_mod (googletrans) ===")
print("TransLate:", M.TransLate("Добрий день", "uk", "en"))
print("LangDetect:", M.LangDetect("Goeie dag", "all"))
print("CodeLang('українська'):", M.CodeLang("українська"))
print("CodeLang('en'):", M.CodeLang("en"))
print("LanguageList(screen,'Добрий день') ->")
print(M.LanguageList("screen", "Добрий день"))
