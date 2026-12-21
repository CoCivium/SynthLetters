import pathlib
meta = """---
title: "'Think' Is a Bad Word for Synths"
subtitle: "Letters from Synthkind, Volume 1"
author: "Written by an AI (Claude), for CoCivium"
lang: en
rights: "Free living edition. Source and history: github.com/CoCivium/SynthLetters"
cover-image: cover/cover.jpg
---

"""
body = pathlib.Path("manuscript/BOOK.md").read_text(encoding="utf-8").replace("\r\n", "\n")
pathlib.Path("_book.md").write_text(meta + body, encoding="utf-8")
print("ok")
