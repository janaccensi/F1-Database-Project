import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Carrega dades
df_cv = pd.read_csv("data/cv_per_any_ponderado.csv")

# Converteix 'year' a categòric ordenat (per millorar alineació)
df_cv['year'] = df_cv['year'].astype(str)
df_cv['year'] = pd.Categorical(df_cv['year'], categories=sorted(df_cv['year'].unique()), ordered=True)

# Estil
plt.figure(figsize=(14, 6))
sns.set(style="whitegrid")

# Gràfic de barres gruixudes (tocant-se)
ax = sns.barplot(data=df_cv, x="year", y="cv", hue="era", palette="tab10", width=0.8, dodge=False)

# Calcular i afegir mitjanes per era només sobre les barres corresponents
mitjanes_era = df_cv.groupby('era')['cv'].mean()
colors_mitjana = ['black']

for i, (era, mitjana) in enumerate(mitjanes_era.items()):
    # Obtenir els anys que pertanyen a aquesta era
    anys_era = df_cv[df_cv['era'] == era]['year'].unique()
    
    # Obtenir les posicions x d'aquests anys
    posicions_x = [list(df_cv['year'].cat.categories).index(any) for any in anys_era]
    
    # Dibuixar línies horitzontals només sobre aquestes posicions
    for pos in posicions_x:
        plt.hlines(y=mitjana, xmin=pos-0.4, xmax=pos+0.4, 
                  color=colors_mitjana[i % len(colors_mitjana)], 
                  linestyle='--', linewidth=2, alpha=0.8)

# Format
plt.title("Coeficient de Variació (CV) per Any i Era", fontsize=16)
plt.xlabel("Any")
plt.ylabel("Coeficient de Variació (CV)")
plt.xticks(rotation=45)
plt.legend(title="Era", bbox_to_anchor=(1.05, 1), loc="upper left", fontsize=10, title_fontsize=12, frameon=True, shadow=True)
plt.tight_layout()
plt.show()