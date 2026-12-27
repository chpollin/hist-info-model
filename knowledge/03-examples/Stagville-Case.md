---
type: knowledge
created: 2026-12-17
updated: 2026-12-27
tags: [evidence, case, depcha, units, historical-information]
status: draft
---

# Stagville Case

## Summary

The Stagville store book of 1808 is the first case on a real source, by the project owner's decision of 2026-12-17. It writes pounds, shillings and pence in two different currencies, and the sign for the pound is the same in both. A sum that ignores the difference is wrong, while the book itself supplies the evidence for telling the two apart. The case was found by an LLM agent on 2026-12-17 in the published transcription. The agent compared page 7956 with its image on 2026-12-27. The other pages are unchecked, no person has verified the entries, and no historian has confirmed the reading.

## Source

- *Blotter Commencing August 1808*, identifier 00133_sv0061, Stagville Accounts, North Carolina. The dissertation introduces the source on p. 23 (Pollin 2025).
- Transcription and images: [FromThePage, Stagville Accounts](https://fromthepage.com/agbedavies/stagville-accounts). A page opens at `https://fromthepage.com/display/display_page?page_id=<id>`, with the page ids used below.
- TEI: `Collections/Stagville/TEI/stagville.1.xml` in [MEDEAEditions/DEPCHA](https://github.com/MEDEAEditions/DEPCHA) at 214a623, published as `o:depcha.stagville.1`. The file and the repository name no licence, so reuse beyond short quotation has to be settled first.

## What the book shows

The account columns on the right count ten shillings to the dollar. Cash of $5 is entered as 2.10.0, $26 as 13.0.0 (page 7897) and three horses at $280 as 140.0.0 (page 7923).

Some descriptions on the left count six shillings to the dollar. A bill of $225.81 is given as L67.14.10 1/2 in the description and as 112.18.1 in the account columns of the same entry (page 7956). On page 7940 bills totalling L67.17 in the description become 113.1.9 in the columns. Both pairs stand in the ratio of six to ten. The transcribers read an abbreviation beside several of these amounts as "V.C.", "VCY" or "VGF", mostly with a question mark. On the image of page 7956 the agent reads "VCy" twice and "V.C." once, and a double mark that seems to repeat "VCy" after three further amounts.

The agent infers that "V.C." means Virginia currency and that the columns are kept in North Carolina currency. The trading partners in Petersburg and Richmond fit this reading. Jefferson reports that the Virginia assembly set the silver dollar at six shillings by law ([*Notes on the State of Virginia*, Query XXI](https://avalon.law.yale.edu/18th_century/jeffvir.asp), passage read on 2026-12-17). No source for ten shillings in North Carolina in 1808 has been found yet. A search summary names eight shillings for the Continental dollar there, so the rate has to be established for the period.

`scripts/check_stagville_case.py` recomputes the figures. They agree with the two ratios to within two pence.

## Deviations inside the source

The recorded totals help to decide doubtful readings.

- Page 7909 has "$2" beside 1.10.0. The total of the account needs 1.10.0, so the dollar figure is probably a misreading or a slip for $3.
- Page 7925 has 14.13.4 for ten months at $100 a year. The total needs 41.13.4, which is also the result of the calculation.
- Page 7956 has L119.4.4 beside 198.4. The ratio gives about 198.14. The image shows 198.4 as well, so the deviation lies in the source and not in the transcription. The price of 21 shillings per hundred pounds confirms L119.4.4.
- The transcription in the dissertation (p. 23) and the current FromThePage text give one pound of shot for James Haley on 1 August 1808, the TEI file gives a quarter pound.

## What the case would test

- Operation. Add the amounts of selected entries and express the result in dollars.
- Distinction to preserve. The wording on the page, the currency read into it, the ratio used and the evidence for that ratio.
- Counterexample. The TEI file encodes amounts as `measure` only on its first pages, there with the single unit `pound`. The pages with two currencies are plain text. Encoding them in the same way would turn L67.17 and 113.1.9 into two amounts in pounds, although they are one sum in two currencies.
- Revision. If the reading of "V.C." changes, every result that depends on it has to be found and recalculated, and results that rest only on the account columns stay as they are.
- Fair comparison. A relational table or the [[Approaches-Comparison#1.3 Bookkeeping Ontology|Bookkeeping Ontology]] with `bk:Unit` and `bk:Conversion` can hold two currencies once someone has told them apart. The comparison has to ask what happens before that decision and after it is revised.

Related requirements are R-S1.2, R-E2.1 and R-A4 in [[Requirements]] and H03 and H05 in the [requirements integration](https://github.com/DigitalHumanitiesCraft/ivory-kleio/blob/codex/temporal-prototype/knowledge/requirements-integration.md).

## Why this case rather than the timber example

The timber measurements in the dissertation (pp. 37–38) compare three modern studies that work from different sources. They contain no single entry that is read in two ways, and a fixture would need new source work. The Stagville book offers entry, rival unit, internal evidence and recorded totals on the same pages.

## Open

- Review the [currency contract](https://github.com/DigitalHumanitiesCraft/ivory-kleio/blob/codex/temporal-prototype/research-artefacts/cases/stagville-currency.md) drafted from page 7956.
- Check the remaining cited entries and the abbreviation against the page images.
- Find period evidence for both currency ratios, and ask a historian of the region whether the practice is already described.
- Settle the licence of transcription and images with the edition.

## Related

- [[Project-Evidence]]
- [[Evaluation-Framework]]
- [[Paper-Outline]]
