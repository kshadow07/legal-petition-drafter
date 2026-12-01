"""Reference generator for partnership-deed-english-v1 (approved 2026-12-01).
Anonymised example: replace placeholders, amounts, ratios and clauses with verified matter facts.
Requires reportlab and Liberation Serif (Times-compatible)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors

F = "/usr/share/fonts/truetype/liberation/"
pdfmetrics.registerFont(TTFont("TNR", F + "LiberationSerif-Regular.ttf"))
pdfmetrics.registerFont(TTFont("TNR-B", F + "LiberationSerif-Bold.ttf"))
pdfmetrics.registerFont(TTFont("TNR-I", F + "LiberationSerif-Italic.ttf"))
pdfmetrics.registerFont(TTFont("TNR-BI", F + "LiberationSerif-BoldItalic.ttf"))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily("TNR", normal="TNR", bold="TNR-B", italic="TNR-I", boldItalic="TNR-BI")

body = ParagraphStyle("b", fontName="TNR", fontSize=12.5, leading=20, alignment=TA_JUSTIFY, spaceAfter=9)
title = ParagraphStyle("t", fontName="TNR-B", fontSize=16, leading=22, alignment=TA_CENTER, spaceAfter=14)
center = ParagraphStyle("c", parent=body, alignment=TA_CENTER, fontName="TNR-B")
left = ParagraphStyle("l", parent=body, alignment=TA_LEFT)
ind = ParagraphStyle("i", parent=body, leftIndent=28)

P = lambda t, s=body: Paragraph(t, s)
s = []

s.append(P("<u>DEED OF PARTNERSHIP</u>", title))
s.append(P("THIS DEED OF PARTNERSHIP is made and executed at Jamshedpur on this ______ day of "
           "________________, 20____,"))
s.append(P("BETWEEN", center))
s.append(P("<b>1. FIRST PARTNER NAME</b>, aged about ____ years, D/o Sri Father's Name, Aadhaar No. XXXX XXXX XXXX, "
           "resident of {{first partner address}}, hereinafter called the <b>&ldquo;FIRST PARTNER&rdquo;</b> "
           "(which expression shall, unless repugnant to the context, include her heirs, legal representatives, "
           "executors and assigns) of the <b>FIRST PART</b>;"))
s.append(P("AND", center))
s.append(P("<b>2. SECOND PARTNER NAME</b>, aged about ____ years, S/o Sri Father's Name, Aadhaar No. XXXX XXXX XXXX, "
           "resident of {{second partner address}}, hereinafter called the <b>&ldquo;SECOND PARTNER&rdquo;</b> (which expression shall, "
           "unless repugnant to the context, include his heirs, legal representatives, executors and assigns) "
           "of the <b>SECOND PART</b>."))
s.append(P("The First Partner and the Second Partner are hereinafter jointly referred to as <b>&ldquo;the Partners&rdquo;</b>."))
s.append(P("<b>WHEREAS</b> the Partners have mutually agreed to carry on business in partnership with effect from "
           "<b>{{commencement date}}</b>, and now desire to reduce the terms and conditions of their partnership into writing."))
s.append(P("<b>NOW, THEREFORE, THIS DEED OF PARTNERSHIP WITNESSETH AND IT IS HEREBY AGREED BY AND BETWEEN THE "
           "PARTNERS AS FOLLOWS:</b>"))

clauses = [
 ("Name of the Firm", "The business of the partnership shall be carried on in the name and style of "
  "<b>&ldquo;M/s FIRM NAME&rdquo;</b>, or such other name as the Partners may mutually decide from time to time."),
 ("Place of Business", "The principal place of business of the Firm shall be at {{business address}}. The Partners may, by mutual consent, "
  "open branches or shift the place of business elsewhere."),
 ("Nature of Business", "The Firm shall carry on the business of manufacturing, preparing, purchasing and selling "
  "sweets, confectionery, namkeen, snacks and other eatables and beverages, including sale for consumption on the "
  "premises (eatery) and by way of takeaway, home delivery and catering, and such other allied or lawful business "
  "as the Partners may mutually decide."),
 ("Commencement and Duration", "The partnership shall be deemed to have commenced on <b>{{commencement date}}</b> and shall be a "
  "<b>partnership at will</b> within the meaning of Section 7 of the Indian Partnership Act, 1932."),
 ("Capital", "The total capital of the Firm shall be <b>Rs. 7,00,000/- (Rupees Seven Lakh only)</b>, contributed by the "
  "Partners as follows:"),
]
n = 0
def clause(h, t):
    global n
    n += 1
    s.append(P(f"<b>{n}.</b> {t}"))
for h, t in clauses:
    clause(h, t)

tbl = Table([
    [P("<b>Partner</b>", left), P("<b>Capital Contributed</b>", left)],
    [P("First Partner Name (First Partner)", left), P("Rs. 5,00,000/- (Rupees Five Lakh only)", left)],
    [P("Second Partner Name (Second Partner)", left), P("Rs. 2,00,000/- (Rupees Two Lakh only)", left)],
    [P("<b>Total</b>", left), P("<b>Rs. 7,00,000/- (Rupees Seven Lakh only)</b>", left)],
], colWidths=[2.6 * inch, 3.3 * inch])
tbl.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.6, colors.black),
                         ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                         ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
s.append(tbl)
s.append(Spacer(1, 10))
s.append(P("Any further capital required for the business shall be brought in by the Partners in such proportion as "
           "they may mutually agree. No interest shall be payable on capital unless agreed in writing by both Partners."))

rest = [
 ("Sharing of Profits", "The net profit of the Firm, after deducting all expenses, outgoings and remuneration (if any), "
  "shall be divided between the Partners in the ratio of <b>80% (Eighty per cent) to the First Partner, First Partner Name</b>, and "
  "<b>20% (Twenty per cent) to the Second Partner, Second Partner Name</b>."),
 ("Sharing of Losses", "Any loss suffered by the Firm, including loss of capital, shall be borne by the Partners in the same "
  "ratio in which profits are shared, that is, <b>80% by the First Partner and 20% by the Second Partner</b>."),
 ("Bank Account and Operation", "The Firm shall open and maintain its current account(s) with any scheduled bank in the "
  "name of the Firm. The said account(s) shall be opened in the name of and <b>operated solely by the First Partner, "
  "First Partner Name</b>, who shall have full power to sign cheques, deposit and withdraw money, make online transfers, obtain loans, "
  "overdraft or credit facilities, and do all acts necessary for banking on behalf of the Firm. The Second Partner shall "
  "have no power to operate the bank account(s) unless specifically authorised in writing by the First Partner."),
 ("Management", "The First Partner shall be the managing partner and shall look after the day-to-day management, finance, "
  "purchases, accounts and dealings with Government departments and authorities. The Second Partner shall assist in the "
  "conduct of the business and shall devote such time as is reasonably required for it."),
 ("Books of Accounts", "Proper books of accounts shall be maintained at the principal place of business and shall be open "
  "to inspection by either Partner at all reasonable times. The accounting year of the Firm shall end on the 31st day of "
  "March every year, when the accounts shall be closed and the profit or loss determined and credited or debited to the "
  "Partners&rsquo; accounts in the agreed ratio."),
 ("Drawings and Remuneration", "Each Partner may withdraw such amounts towards drawings as may be mutually agreed, which "
  "shall be adjusted against his/her share of profit. Working Partners may be paid remuneration as mutually agreed in "
  "writing, within the limits permitted under Section 40(b) of the Income Tax Act, 1961."),
 ("Restrictions on Partners", "Neither Partner shall, without the written consent of the other: (a) stand surety or "
  "guarantor for any person on behalf of the Firm; (b) assign, mortgage or charge his/her share in the Firm; (c) carry on "
  "any business similar to or competing with the business of the Firm; or (d) admit any new partner."),
 ("Retirement", "Any Partner may retire from the Firm by giving not less than three (3) months&rsquo; notice in writing to "
  "the other Partner. The retiring Partner shall be paid the balance standing to his/her credit as per the accounts on "
  "the date of retirement."),
 ("Death or Insolvency", "The death, retirement or insolvency of a Partner shall not dissolve the Firm. The surviving or "
  "continuing Partner may continue the business, either alone or by admitting the legal heir(s) of the deceased Partner "
  "or any other person as partner, and the legal heir(s) shall be paid the dues of the deceased Partner as per accounts."),
 ("Dissolution", "On dissolution, the assets of the Firm shall be realised and applied first to pay the debts and "
  "liabilities of the Firm, then to repay the capital of the Partners, and the surplus or deficiency, if any, shall be "
  "shared in the profit-sharing ratio of 80:20."),
 ("Arbitration", "All disputes between the Partners, or between a Partner and the legal heirs of the other, relating to "
  "this Deed or the business of the Firm, shall be referred to arbitration under the Arbitration and Conciliation Act, "
  "1996, and the seat of arbitration shall be Jamshedpur."),
 ("Residual Matters", "In all matters not specifically provided for in this Deed, the provisions of the Indian Partnership "
  "Act, 1932 shall apply. Any amendment to this Deed shall be valid only if made in writing and signed by both Partners."),
]
for h, t in rest:
    clause(h, t)

sig = Table([
    [P("<b>FIRST PARTNER</b>", left), P("<b>SECOND PARTNER</b>", left)],
    [Spacer(1, 40), Spacer(1, 40)],
    [P("(FIRST PARTNER NAME)", left), P("(SECOND PARTNER NAME)", left)],
], colWidths=[3.1 * inch, 3.1 * inch])
wit = [P("<b>WITNESSES:</b>", left)]
for i in (1, 2):
    wit.append(P(f"{i}. Signature: ______________________________", left))
    wit.append(P("&nbsp;&nbsp;&nbsp;&nbsp;Name: ______________________________", left))
    wit.append(P("&nbsp;&nbsp;&nbsp;&nbsp;Address: ______________________________", left))
    wit.append(Spacer(1, 6))
s.append(KeepTogether([
    P("<b>IN WITNESS WHEREOF</b> the Partners have signed this Deed of Partnership at Jamshedpur on the day, month and "
      "year first above written, after having read and understood its contents."),
    Spacer(1, 10), sig, Spacer(1, 22)] + wit))

doc = SimpleDocTemplate("Partnership_Deed.pdf", pagesize=A4,
                        leftMargin=1.5 * inch, rightMargin=1 * inch, topMargin=2 * inch, bottomMargin=1 * inch,
                        title="Deed of Partnership", author="")
doc.build(s)
