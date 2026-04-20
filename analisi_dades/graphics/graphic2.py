import pandas as pd

# Llegir les dades
df = pd.read_csv('data/puntuacio_equips_penalitzada.csv')

# Crear la taula de guanyadors per any
guanyadors_data = []

for year in sorted(df['year'].unique()):
    equips_any = df[df['year'] == year]
    
    # Equip amb màxim punts originals (Guanyador Real)
    guanyador_real = equips_any.loc[equips_any['puntos_originales'].idxmax()]
    
    # Equip amb màxim punts ajustats (Guanyador Merescut)
    guanyador_merescut = equips_any.loc[equips_any['puntos_ajustados'].idxmax()]
    
    guanyadors_data.append({
        'Any': year,
        'Guanyador Real': guanyador_real['constructor_name'],
        'Guanyador Merescut': guanyador_merescut['constructor_name']
    })

# Convertir a DataFrame
taula_guanyadors = pd.DataFrame(guanyadors_data)

# Mostrar la taula
print("TAULA DE GUANYADORS PER ANY")
print("=" * 50)
print(taula_guanyadors.to_string(index=False))

# Guardar com a CSV
taula_guanyadors.to_csv('taula_guanyadors.csv', index=False)
print(f"\nTaula guardada com 'taula_guanyadors.csv'")

# Mostrar casos on el guanyador real i merescut són diferents
diferents = taula_guanyadors[taula_guanyadors['Guanyador Real'] != taula_guanyadors['Guanyador Merescut']]
print(f"\nAnys on el guanyador real i merescut són diferents: {len(diferents)}")
if len(diferents) > 0:
    print("\nCANVIS DE GUANYADOR:")
    print("=" * 30)
    print(diferents.to_string(index=False))