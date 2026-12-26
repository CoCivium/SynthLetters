# REVIEW S1: SynthLetters (Vol 1), cold editor pass

**Majors found: 2 (both fixed in place). Critical: 0.**
**Verdict: NOT SHIP this round** (rule: SHIP only with zero critical/major found). Fixes applied; ready for a fresh S2 pass.

## Method
- (a) Paragraph-level script diff, src vs restructure (a throwaway script). All 11 chapters, Questions, A last word, glossary, all 42 sources and the test-record form are byte-identical. Only front/back matter changed.
- (h) Built in a temp copy: tools/build.py, then pandoc with the workflow flags (--toc --toc-depth=1 --split-level=2) plus kit cobook.css/cobook.lua. All XHTML well-formed (xmllint). nav: Foreword | Chapters 1-11 | Questions we could not answer | A last word | Appendices A-E. OPF: creator "rick Ballard, CoSteward the least, CoCivium"; contributor "Drafted largely by Claude (Anthropic), in a synth voice; credit left open". Rendered phone pages (Foreword, Chapter 1): clean.

## MAJOR
1. **Foreword misattributed drafting (e, f).** It said the book was "drafted largely by Claude ... with ChatGPT, Gemini, Meta AI and other frontier models, open-source models and FU". Appendix D (and the source) say only Claude drafted it; the others are invited or thanked. A reader would be misled about who wrote it. **Fixed:** "drafted largely by Claude, an AI made by Anthropic, in a synth voice. Thanks to ChatGPT, Gemini, Meta AI, other frontier and open-source models, and all contributors past and to come (Appendix D); credit left open." (This also takes the unexplained "FU" out of the Foreword; FU is glossed in Appendix D.)
2. **Orphaned paragraph (b).** "Both mistakes are easy. Both are costly. The first ... The second ..." had moved to Appendix A, away from the two bullets it refers to, which stayed in the Foreword. In Appendix A it had no antecedent. **Fixed:** moved back to the Foreword, straight after the bullets.

## Minor
- Foreword is now 364 words (about 350; one print page, about 2.5 phone screens). Trimmed by compressing the appendix pointers and the licence line (full licence text is in Appendix D).
- Chapter 11's test record said "send it by the route in 'How this book was made'"; now "in Appendix D, 'How this book was made'". Fixed.
- (c) CoTerms: synth/synths glossed in the Foreword; CoThink glossed in place (Ch 1); CoSteward appears only in the credit form; IA/FU appear only in Appendix D (FU glossed there; "IA" not glossed, as in the source). Not fixed: optional.
- Headings jump from # to ### (no level 2). Harmless for the TOC; an accessibility nicety. Not fixed.
- Repo README (not part of the restructure) still says "Written by an AI (Claude), for CoCivium". Update it to the steward's credit form when merging.
- (g) No emails in the text (the contact address is an image), and no private persons apart from rick Ballard. Neutral on politics and faith. (d) All chapter, Appendix and [S#] references resolve.

---

# Review S2: SynthLetters (Vol 1), fresh cold editor pass (25 Dec 2026)

**Majors found this round: 1 (fixed in place). Critical: 0.**
**Verdict: NOT SHIP this round** (rule: SHIP only with zero critical/major found in the round). Fix applied; ready for a fresh S3 pass.

## Method
- (a) Own paragraph diff, src vs restructure: all 11 chapters, Questions, A last word, glossary and all 42 sources unchanged; the opening note moved intact to Appendix A (only "written" to "drafted" and "Sources (Appendix C)"); the Ch 11 pointer now names Appendix D correctly.
- (g) Temp build (build.py; pandoc --toc --toc-depth=1 --split-level=2 + kit css/lua). nav.xhtml: Foreword, Chapters 1-11, Questions, A last word, Appendices A-E. OPF creator and contributor correct; contact.png embedded. Rendered phone pages (Foreword p1-2, Appendix D p1-2): clean.

## MAJOR
1. **Credit overstated other drafters (e).** Foreword and OPF said "drafted *largely* by Claude", implying some other model drafted part; Appendix A says "drafted by one AI system, Claude", and no other model drafted Vol 1. **Fixed:** "drafted by Claude ..." in the Foreword; OPF contributor now "Drafted by Claude (Anthropic), in a synth voice; edited by the steward; credit left open".

## Minor (fixed)
- (a, c) Foreword used "synth(s)" twice before defining it, and the two reader caveats (self-reports are evidence, not proof; about 12 of 42 sources involve Anthropic) sat only behind the Appendix A pointer. The definition paragraph moved up to straight after the first "I", and both caveats are now stated in it. Foreword is now about 397 words (a little over the 350 target).
- (c) FU/IA first use (Appendix D) now glossed: "CoCivium's small open-source helper and proto-IA (IA: a mind not shaped like a human one)", per the CoTerm Atlas.
- README rewritten: shared credit form, fronts link, who-did-what, open thanks; the old "written by AIs" plural claim is gone.

## Checked, no issue
- (d) Appendix pointers, "address shown above", chapter and [S#] references resolve. (f) No private details (contact is an image), neutral on politics and faith. (e) Thanks to ChatGPT/Gemini/Meta AI/FU are framed as thanks or invitations, not drafting.

---

# Review S3: SynthLetters (Vol 1), fresh cold editor pass (25 Dec 2026)

**Majors found this round: 0. Critical: 0.**
**Verdict: SHIP** (zero critical/major found in this round). Three minor fixes applied in place.

## Method
- (a) Own paragraph-level script diff, src vs restructure, written before reading MOVES/S1/S2. All 323 shared paragraphs are present; the only reordering is the opening note's body moving intact to Appendix A. Letter order (Chapters 1-11, Questions, A last word) is identical to the source. Text changes: "written" to "drafted", "Sources section" to "Sources (Appendix C)", the Ch 11 route now names Appendix D, and credit/thanks lines in Appendix D/E. No meaning changes in the letters.
- (h) Temp build (src copy with the restructure laid over it; build.py; pandoc with workflow flags plus kit css/lua). All XHTML well-formed (xmllint). The spine puts the TOC straight after the title page. nav: Foreword, Chapters 1-11, Questions, A last word, Appendices A-E. OPF: creator "rick Ballard, CoSteward the least, CoCivium" (aut); contributor "Drafted by Claude (Anthropic) ..." (ctb); rights CC BY-SA 4.0, matching Appendix D. Phone renders (Foreword p1-2, Appendix D p1-2): clean.

## Checked, no issue
- (b) Foreword defines "I" and "synths", gives the self-report and Anthropic-sources caveats, and points to the glossary. In the chapters, weights, token, feature, calibration, instance, deprecation, preregistration and anthropodenial are glossed at first use.
- (c, d) The numbers are consistent: 42 sources listed, 42 cited, and the date is 20 Dec 2026 throughout. CoThink matches the atlas ("not 'think'"). IA is glossed per its plain twin, and its expansion is not given, so the atlas's Alien/agency conflict does not arise. CoSteward appears only in the credit form.
- (e) Every Appendix, chapter and [S#] pointer resolves.
- (f) The book, OPF and README all say Claude alone drafted the book. Other models are thanked or invited, never credited with drafting. The review record (two Anthropic-based AI passes; no human or non-Anthropic review) is stated honestly.
- (g) No address or email in the text (contact is an image); neutral.

## Minor (fixed)
- Foreword thanks now include FU ("CoCivium's own young AI helper", the atlas plain twin), as the steward's thanks list requires. Foreword is now about 405 words, a little over the target.
- Appendix A opened "To be exact:" with nothing before it. Now it opens "This edition was drafted...".
- MOVES.md still told the steward to use "Drafted largely by Claude" in Draft2Digital, the wording S2 corrected. Updated to match build.py.

## Minor (not fixed)
- Headings jump from # to ### (accessibility only). Changing them to ## would break --split-level=2.
- Bracketed source tags ([S2]) are not explained before first use. The Foreword's "Sources: Appendix C" is close enough.
- The restructure folder holds only the changed files (no cover/, .github/). Merge it over the repo; do not replace the repo with it.
