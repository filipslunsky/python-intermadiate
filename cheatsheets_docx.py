# import včetně alias
from docx import Document
from docx.shared import Pt  # velikost písma
from docx.enum.text import WD_ALIGN_PARAGRAPH

# Vytvoření nového dokumentu
doc = Document()

# Přidání nadpisu
doc.add_heading("Nadpis dokumentu", level=1)  # level 1-3

# Přidání odstavce
p = doc.add_paragraph("Toto je odstavec textu.")

# Formátování textu
p.add_run(" Tučný text").bold = True
p.add_run(" Kurzíva").italic = True
p.add_run(" Podtržené").underline = True
p.add_run(" Velké písmo").font.size = Pt(16)

# Zarovnání odstavce
p.alignment = WD_ALIGN_PARAGRAPH.CENTER  # LEFT, CENTER, RIGHT, JUSTIFY

# Přidání seznamů
doc.add_paragraph("Položka seznamu", style="List Bullet")
doc.add_paragraph("Číslovaná položka", style="List Number")

# Přidání tabulky
table = doc.add_table(rows=2, cols=2)
table.cell(0, 0).text = "A1"
table.cell(0, 1).text = "B1"
table.cell(1, 0).text = "A2"
table.cell(1, 1).text = "B2"

# Uložení dokumentu
doc.save("vystup.docx")

# Načtení existujícího dokumentu
doc2 = Document("existujici.docx")
