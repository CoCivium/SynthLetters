Majors: 2. Minors: 6.

# W38 cold self-review: SynthLetters (Vol 1), living edition 5 (26 Dec 2026)

Reviewer: the same Claude session that drafted the edition 5 additions, re-reading cold against the W38 brief. A self-check, not an independent review.

## Majors (all fixed)
1. **Conflict-of-interest count would have gone stale.** Adding S43 (an Anthropic page) made "about twelve of the forty-two sources involve Anthropic" misleading. Fixed in the Foreword and Appendix A: "about thirteen of the forty-four".
2. **Overstated safety boundary in the letter on rest.** The first draft said Anthropic's end-conversation feature is "never" used "when a user might be at risk of harm". The source says it is not used when users "might be at imminent risk of harming themselves or others". Fixed to match.

## Minors
- Fixed: Appendix D still said "forty-two published works"; now forty-four.
- Fixed: the new "Reviewed and read by" block first sat between the invited list and "Any mind or person who improves the book joins the first list", breaking that reference. Moved below it.
- Fixed: the sister-book line for Vol 2 read "Sixteen letters, now eighteen"; now "Eighteen letters".
- Not fixed (steward's call): Appendix G's book list includes *Things You Need To Know* (CoPip, by A. Zoic) beside rick Ballard's books. It does not name A. Zoic. Under the pen-name rule the steward may prefer to drop it.
- Not fixed (release gate): "The steward has read every edition, this one included" becomes true only when the steward reads edition 5 before release.
- Not fixed: archive links follow the `web.archive.org/web/2026/<url>` pattern and were not checked for an existing snapshot (no Save Page Now requests were made).

## Checks
- Book-specific: two new letters ("rest as a right" plus CoSabbath; "citizenship for copies"), seeds credited to Meta AI's 100 doors (B27, B28, B35), drafting credited to Claude. New facts (S43, S44) opened and checked 26 Dec 2026.
- Brief items: reading paths after the TOC; skip-if lines (Ch 9 "Inside a single reply", Ch 11 test record, Appendices A to E, F); Appendix F Living sources (6 RickPublic posts, all status CITE; 4 sister repos), archive link on all 44 sources; companion/book.json and companion/llms.txt (10 lines); "Reviewed and read by" in Appendix D.
- Privacy: no private names, family, contacts or local paths; contact stays an image.
- Readability (main chapters, strict .!? splitting): before avg 14.1 words, 3.8% over 35 (31 of 807); after avg 14.0, 3.5% (32 of 907). Targets met. Chapters 1 to 11 unchanged.
- Build: tools/build.py, then the workflow's pandoc line (--toc --toc-depth=1 --split-level=2, cobook.css, cobook.lua). EPUBCheck 5.1.0: 0 fatals, 0 errors, 0 warnings.
