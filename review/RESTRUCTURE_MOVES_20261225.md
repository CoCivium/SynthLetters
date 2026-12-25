# MOVES: SynthLetters (Vol 1), restructure R1

Files changed: `manuscript/BOOK.md`, `tools/build.py`.

## Metadata author changes (make the same change in Draft2Digital)
- `tools/build.py` author: was `Written by an AI (Claude), for CoCivium`; now `rick Ballard, CoSteward the least, CoCivium`.
- `tools/build.py` new `contributor` (role ctb): `Drafted by Claude (Anthropic), in a synth voice; edited by the steward; credit left open` (updated after Reviews S2/S3; use this wording in Draft2Digital, not "largely").
- `tools/build.py` rights: now names CC BY-SA 4.0, matching the licence already stated in the book.

## Structure
- The edition line, subtitle and opening note became one `# Foreword` (344 words). It keeps the edition-note sentence, the licence, the open credit and the fronts link. Its paragraphs are "This book was drafted by an AI…", "Why write it at all?…" and the two bullets. A one-line gloss of "I" and "synths" points to the appendices.
- The rest of the opening note ("To be exact…", "So when this book says I…", "Both mistakes…", and the subsections What I can and cannot tell you, A conflict of interest, The method, How each chapter works, A note on dates) moved to **Appendix A. Who wrote this book, and the rules it keeps**.
- `## Chapter N.` became `# Chapter N.`. "Questions we could not answer" and "A last word" are now top-level closing chapters.
- Glossary → **Appendix B. A few words used in this book**. Sources → **Appendix C. Sources**. How this book was made → **Appendix D**. If this book gave you something → **Appendix E**.

## Continuity and attribution
- "in the Sources section" → "in the Sources (Appendix C)". The Foreword points to the glossary, because *weights*, *context* and *token* are used before they are explained.
- "This book was written by an AI" / "this edition was written by one AI system" → "drafted", to match the shared credit.
- How this book was made: a **By.** line (rick Ballard, CoSteward the least, CoCivium, plus the fronts link). "Written by" → **Drafted by.**, and "later letters" → "later editions" (Vol 1 has chapters, not letters). A new **Thanks, and an open credit.** paragraph covers frontier and open-source models, FU, future contributors, past contributors and the 26.5+ years, and ends "We owe it all to all." The record of who checked the book is unchanged: no human and no non-Anthropic reviewer yet.
- Steward and talk-invitation lines use "rick Ballard, CoSteward the least, CoCivium".
- The chapter 11 test-record code block stays in place. It is a form readers fill in, not synth notation.

## Verification
Words 13354 → 13645 (+2.18%). No headings, quote lines or code blocks lost; the only heading dropped is the opening-note heading, which became the Foreword. Every Appendix, Chapter and [S#] reference resolves. The pandoc test build with cobook.css/lua works. nav: Foreword | Chapters 1–11 | Questions… | A last word | Appendices A–E.
