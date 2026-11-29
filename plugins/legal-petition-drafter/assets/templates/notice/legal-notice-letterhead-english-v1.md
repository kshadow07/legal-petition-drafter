# Template: English Legal Notice on Harendra Kumar Sinha letterhead (v1)

Approved by the user on 2026-11-29 from his "Second Legal Notice – Chawla Enterprises" sample. This is the default format for any English legal notice sent by Harendra Kumar Sinha, Advocate, whatever the subject: recovery, family partition, eviction, and so on. Use only the format. Never copy facts from the sample or from earlier notices.

Files:
- `legal-notice-letterhead-english-v1.html`: skeleton with letterhead and `{{PLACEHOLDERS}}`.
- `../../styles/letterhead-notice.css`: page, letterhead and body styles.

Render with WeasyPrint, passing the CSS as a stylesheet. Deliver a PDF unless Word is asked for.

## Page layout
- A4 portrait. Margins: top 71 mm (the letterhead sits in it), right 24 mm, bottom 22 mm, left 28 mm.
- **The printed letterhead replaces the default 85 mm blank top gap** for this document type.
- Carlito (Calibri-compatible) 12 pt, line-height 2 (double spaced), justified.
- Footer at the bottom right of every page: `Page | n`. No other footer or caption line.

## Letterhead (a running header that repeats on EVERY page)
- Left: `HARENDRA KUMAR SINHA` in 20 pt bold. Below it, in 10.5 pt bold: `M.A., L.L.B., ADVOCATE.` / `JAMSHEDPUR COURT.`
- Right column, 8 pt:
  - Bold, underlined `Court office :`, then: Table No.60, First floor, / Bar Association Building, / Hume Pipe Road, Bhuiyadih, / Back Side, M.G.M. Hospital, / Jamshedpur.
  - Bold, underlined `Residence cum office :`, then: Harharguttu (Near Post office) / Phone No.0657-2298181, / Mobile : 9334614776. / Email : harendrakr.sinha75@gmail.com
- A full-width double rule: a thick 2 pt line over a thin 0.6 pt line.
- Under the rule, right-aligned on every page: `Date : ............................`

## Body structure, in order
1. `To,` then the addressee block, single-spaced and indented. Number several noticees `1)`, `2)`. Bold each name, and the mobile number if one is given.
2. `Subject :-`, with the label and subject in bold and underlined, and a hanging indent.
3. `Sir,`
4. Opening, first line indented: "Under instruction from my client, {{client, description, full address}}, I am giving you this Legal Notice as under:-". For a follow-up use "Second and Final Legal Notice" and cite the earlier notice's date and postal receipt numbers.
5. Numbered paragraphs `1.` `2.` …, each starting "That …", with a hanging indent. Call the recipient "you noticee" (or "you noticees"). Indent sub-points `(a)`, `(b)`, `(c)` further.
6. Closing paragraphs, in this order:
   - the legal action available to the client, if any;
   - who bears the costs;
   - the demand: "That by way of this Legal Notice, I, on behalf of my client, hereby call upon you noticee to … within **15 days of receipt of this notice**, failing which … without any further notice, and all cost and consequences thereof shall be on you noticee.";
   - "That a copy of this notice has been retained in my office for record and future necessary action."
7. `Thanking you.` (centred), `Yours faithfully,` (right), signature space, then centred in the right half: `(HARENDRA KUMAR SINHA)` / `Advocate.`

## Tone and formatting
- Plain, firm legal English. Dates as DD/MM/YYYY. Amounts like Rs.68,473/- with the amount also in words.
- Bold only the key items: amounts, deadlines, Khata/Plot numbers, statutory sections and kinds of proceedings.
- No separate schedule table. Put property details inside the relevant numbered paragraph.
- No "Copy to" block; the paragraph about keeping a copy covers it.
