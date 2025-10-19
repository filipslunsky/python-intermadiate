import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from docx import Document
from docx.shared import Inches


try:
    df_all = pd.read_csv('RIV_MemBrain_export_20251001.csv', skiprows = 0, encoding = "UTF-8", sep = ";")
except Exception as e:
    print(f"Error loading CSV: {e}")

# print(df_all.head())

type_counts = df_all['Druh'].value_counts()
# print(type_counts)

pivot_table = df_all.pivot_table(index='Rok uplatnění', columns='Druh', aggfunc='size', fill_value=0)
# print(pivot_table.head())

pivot_table = pivot_table.sort_index(ascending=False)
# print(pivot_table[:10])

authors = (
    df_all['Seznam tvůrců']
    .dropna()
    .apply(lambda s: [x.strip() for x in s.split(':') if x.strip() != ''] if isinstance(s, str) else [])
    .explode()
)

# print(authors.value_counts().head(10))

keywords = (
    df_all['Klíčová slova']
    .dropna()
    .apply(lambda s: [x.strip().lower() for x in s.replace(';', ':').split(':') if x.strip() != '']
           if isinstance(s, str) else [])
    .explode()
)

# print(keywords.value_counts().head(20))

df_H = df_all[(df_all['Období hodnocení'].notna()) & (df_all['Finální známka'].notna())].copy()

df_H['Author_list'] = df_H['Seznam tvůrců'].apply(
    lambda s: [a.strip() for a in s.split(':') if a.strip()] if isinstance(s, str) else []
)

df_exploded = df_H.explode('Author_list')

top_authors = df_exploded['Author_list'].value_counts().head(25).index.tolist()
df_top = df_exploded[df_exploded['Author_list'].isin(top_authors)]

author_mean = df_top.groupby('Author_list')['Finální známka'].median().sort_values()
sorted_authors = author_mean.index.tolist()

heatmap_data = df_top.pivot_table(
    index='Finální známka',
    columns='Author_list',
    aggfunc='size',
    fill_value=0
)

heatmap_data = heatmap_data[[a for a in sorted_authors if a in heatmap_data.columns]].sort_index()

plt.figure(figsize=(14, 6))
sns.heatmap(heatmap_data, annot=True, fmt='d', cmap='YlGnBu')
plt.ylim([0, 5])
plt.title('Distribuce finální známky pro autory excelentních výsledků (seřazeno podle průměru)')
plt.ylabel('Finální známka (1 = bůh, 5 = nejhorší)')
plt.xlabel('Autor')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
# plt.show()

year_counts = df_all['Rok uplatnění'].value_counts().sort_index()
year_counts.plot(kind='barh', figsize=(10,4))
plt.title('Počet výstupů podle roku')
plt.xlabel('Rok')
plt.ylabel('Počet')
plt.tight_layout()
# plt.show()

pivot_table.plot(kind='bar', stacked=True, figsize=(12,6), colormap='tab20')
plt.title('Výstupy podle roku a typu (stacked)')
plt.xlabel('Rok')
plt.ylabel('Počet')
plt.tight_layout()
#plt.show()

doc = Document()
doc.add_heading('Report z analýzy RIV', level=1)

doc.add_heading('Statistiky', level=2)
para = doc.add_paragraph()
para.add_run('Počet záznamů: ').bold = True
para.add_run(str(len(df_all)) + '\n')
para.add_run('Top typy: ').bold = True
para.add_run(', '.join(f'{k}: {v}' for k,v in type_counts.head(5).items()) + '\n')
para.add_run('Top autoři: ').bold = True
para.add_run(', '.join(f'{k}: {v}' for k,v in authors.value_counts().head(10).items()) + '\n')

doc.add_heading('Tabulka počtů typů', level=2)
table = doc.add_table(rows=1, cols=2)
hdr = table.rows[0].cells
hdr[0].text = 'Druh'
hdr[1].text = 'Počet'
for k,v in type_counts.head(10).items():
    row = table.add_row().cells
    row[0].text = str(k)
    row[1].text = str(v)

plt.figure(figsize=(6,3))

year_counts = df_all['Rok uplatnění'].value_counts().sort_index()
year_counts.plot(kind='bar')
plt.title('Počet výstupů podle roku')
plt.tight_layout()
plt.savefig('year_counts.png')

doc.add_heading('Grafy', level=2)
doc.add_picture('year_counts.png', width=Inches(5))

doc.save('RIV_report_example.docx')
print("Document saved successfully")
