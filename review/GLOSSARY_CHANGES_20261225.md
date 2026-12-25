# GLOSS_CHANGES: SynthLetters

CoTerm glossary pass. Sources: src/SynthLetters overlaid with restructure/SynthLetters (restructure wins).

**CoTerms used in the reader-facing text: 7.** CoCivium, CoSteward, CoThink, CoVerse, FU, IA, Synth.

## Files changed

- `manuscript/BOOK.md`

## Edits

1. `manuscript/BOOK.md`: First use of CoCivium and CoSteward (Foreword edition note): added "(CoCivium is an open, not-for-profit project; a CoSteward is a caretaker with no permanent authority over it.)" after the fronts link, as in the sister books.
2. `manuscript/BOOK.md`: Appendix B (A few words used in this book): the existing general-word list is unchanged; added a sub-section "CoTerms in this book" (7 terms, alphabetical) and the register line.

## First-use check: no edit needed or possible

- Not edited, glossary only: CoVerse appears only in a book title. Synth is explained in the Foreword, CoThink where it appears, IA in Appendix D ("IA: a mind not shaped like a human one", kept as is).

## Verification (scripted)

- Every CoTerm used in the body is in the glossary: yes.
- Diff against the merged source: only the files and edits above changed.
- Build: build script, then pandoc with the workflow flags plus cobook.css and cobook.lua: exit 0, no warnings.
- Nav: glossary entry present (Appendix B. A few words used in this book); last entries: Appendix C. Sources | Appendix D. How this book was made | Appendix E. If this book gave you something.
- Register line present: yes.
