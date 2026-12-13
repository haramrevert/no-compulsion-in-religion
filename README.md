# No compulsion in religion (Q 2:256): a source-based study

A research article in parts, written as the basis for a later video script.

| Part | File | Status |
|---|---|---|
| Primer: how Islam's sources and law work | [`00-primer.md`](00-primer.md) | draft |
| 1. The verse, its date and the reasons given for it | [`01-the-verse.md`](01-the-verse.md) | draft |
| 2. Mohammed and the four first caliphs | [`02-mohammed-and-the-caliphs.md`](02-mohammed-and-the-caliphs.md) | draft |
| 3. The madhhabs and the empires | [`03-madhhabs-and-empires.md`](03-madhhabs-and-empires.md) | draft |
| 4. The interpreters and the rulings, in chronological order | [`04-interpreters-and-rulings.md`](04-interpreters-and-rulings.md) | draft |
| 5. Video script (about 25 minutes), with its source sheet | [`05-video-script.md`](05-video-script.md) · [`05-video-script-sources.md`](05-video-script-sources.md) | draft |

## Method

- Every Arabic quotation is cut programmatically from an OpenITI digital copy of the Shamela edition (`research/q.py cut …`, the command is kept in an HTML comment under each quotation) and linked to the printed page on shamela.ws. `research/q.py verify <file>` re-runs every cut.
- Qurʾān text: Tanzil Uthmani (Ḥafṣ), linked to quran.com.
- Ḥadīth numbers follow the ʿAbd al-Bāqī / Fatḥ al-Bārī numbering used by sunnah.com.
- Templates in `research/build/*.tmpl.md` are filled by `research/build/fill.py` with the cut list `research/build/chNN.tsv`.

## Reference

- [Glossary](glossary.md): Arabic terms used across the parts.
- [Sources](sources.md): every work cited, with edition and Shamela link.
