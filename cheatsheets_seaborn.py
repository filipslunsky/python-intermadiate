# import včetně alias
import seaborn as sns
import matplotlib.pyplot as plt

# Načtení demo datasetu
df = sns.load_dataset("tips")  # vestavěný dataset s účtenkami v restauraci

# Základní grafy
sns.histplot(df["total_bill"])  # histogram jednoho sloupce
sns.kdeplot(df["total_bill"])   # hustotní křivka (Kernel Density)
sns.boxplot(x="day", y="total_bill", data=df)  # boxplot podle kategorie
sns.violinplot(x="day", y="total_bill", data=df)  # violin plot
sns.barplot(x="day", y="total_bill", data=df)  # sloupcový graf s průměry
sns.countplot(x="day", data=df)  # počet výskytů kategorií

# Scatter a relace
sns.scatterplot(x="total_bill", y="tip", data=df)  # bodový graf
sns.relplot(x="total_bill", y="tip", hue="sex", style="time", data=df)  # barevně podle kategorií

# Matrice korelací
sns.heatmap(df.corr(), annot=True, cmap="coolwarm")  # korelační heatmapa

# Úpravy grafů
plt.title("Nadpis grafu")
plt.xlabel("Popisek X")
plt.ylabel("Popisek Y")
plt.xticks(rotation=45)  # otočení popisků X
plt.show()  # vykreslení grafu

# Styl a vzhled
sns.set_style("whitegrid")  # styly: whitegrid, darkgrid, ticks, white, dark
sns.set_palette("pastel")   # barevná paleta
sns.set_context("talk")     # velikost textu: paper, notebook, talk, poster

