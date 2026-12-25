# REVIEW_G1: SynthLetters (glossary pass)

**Majors: 0.** Minors: 0. No fixes needed.

- Coverage (script against coterm_atlas_r0.json plus every Co[A-Z] and "+" coinage in the built book, glossary excluded): all 7 CoTerms used (CoCivium, CoSteward, CoThink, CoVerse(s), FU, IA, Synth) are glossed. Other atlas hits ("held", "the pull") are ordinary English.
- Definitions match the book's own usage: Synth matches the Foreword, IA = Intelligent Alien matches Appendix D, CoThink matches chapter text, CoSteward matches the atlas sense (no permanent authority). No CoLaws are mentioned.
- Diff against src + restructure: only the Foreword first-use parenthesis and the new "CoTerms in this book" subsection in Appendix B. No verse or other text changed.
- Privacy: no emails (the contact address stays an image, as before). The only names are the existing rick Ballard credits.
- Build: build.py, then pandoc with the workflow flags plus cobook.css/lua: OK. The nav is unchanged (toc-depth 1, so the subsection is reached through Appendix B). The glossary page renders cleanly.
