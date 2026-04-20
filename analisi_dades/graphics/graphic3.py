import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Llegir les dades
df = pd.read_csv('data/puntuacio_equips_penalitzada.csv')

# Calcular CV per any utilitzant punts ajustats
cv_per_any = []

for year in sorted(df['year'].unique()):
    equips_any = df[df['year'] == year]
    punts_ajustats = equips_any['puntos_ajustados']
    
    # Calcular estadístiques
    mitjana = punts_ajustats.mean()
    desviacio = punts_ajustats.std()
    cv = desviacio / mitjana if mitjana > 0 else 0
    
    cv_per_any.append({
        'year': year,
        'era': equips_any['era'].iloc[0],
        'num_equips': len(equips_any),
        'mitjana_punts': mitjana,
        'desviacio_punts': desviacio,
        'cv': cv,
        'igualtat': 'Alta' if cv < 0.5 else 'Mitjana' if cv < 1.0 else 'Baixa'
    })

# Convertir a DataFrame
igualtat_df = pd.DataFrame(cv_per_any)

# Mostrar resultats
print("IGUALTAT ENTRE EQUIPS PER ANY (CV dels punts ajustats)")
print("=" * 60)
print(f"{'Any':<6} {'Era':<35} {'CV':<8} {'Igualtat'}")
print("-" * 60)

for _, row in igualtat_df.iterrows():
    print(f"{row['year']:<6} {row['era']:<35} {row['cv']:<8.3f} {row['igualtat']}")

# Guardar resultats
igualtat_df.to_csv('igualtat_equips_per_any.csv', index=False)

# Estadístiques per era
print(f"\n\nIGUALTAT MITJANA PER ERA:")
print("=" * 40)
igualtat_per_era = igualtat_df.groupby('era')['cv'].agg(['mean', 'std', 'count']).round(3)
print(igualtat_per_era)

# Trobar anys més i menys igualats
any_mes_igualat = igualtat_df.loc[igualtat_df['cv'].idxmin()]
any_menys_igualat = igualtat_df.loc[igualtat_df['cv'].idxmax()]

print(f"\nAny MÉS IGUALAT: {any_mes_igualat['year']} (CV = {any_mes_igualat['cv']:.3f})")
print(f"Any MENYS IGUALAT: {any_menys_igualat['year']} (CV = {any_menys_igualat['cv']:.3f})")

# Visualització
plt.figure(figsize=(15, 8))
colors = {'Era de la Seguretat i l\'Evolució Analògica': 'blue',
          'Era de l\'Eficiència Aerodinàmica': 'green', 
          'Era Híbrida Inicial': 'orange',
          'Era de la Màxima Càrrega Aerodinàmica': 'red',
          'Era del Nou Efecte Terra': 'purple'}

for era in igualtat_df['era'].unique():
    data_era = igualtat_df[igualtat_df['era'] == era]
    plt.scatter(data_era['year'], data_era['cv'], 
               color=colors[era], label=era, s=50, alpha=0.7)

plt.axhline(y=0.5, color='gray', linestyle='--', alpha=0.5, label='Llindar Alta Igualtat')
plt.axhline(y=1.0, color='gray', linestyle=':', alpha=0.5, label='Llindar Baixa Igualtat')

plt.xlabel('Any')
plt.ylabel('Coeficient de Variació (CV)')
plt.title('Igualtat entre Equips per Any\n(CV dels Punts Ajustats - Menor CV = Més Igualat)')
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()