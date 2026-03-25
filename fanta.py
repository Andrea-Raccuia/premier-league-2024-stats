import pandas as pd
import numpy as np
from matplotlib import pyplot as plt

# Load match data from CSV
df = pd.read_csv(r"C:\Users\Utente\Downloads\fixtures.csv")

# --- Goals scored ---
# Sum goals scored at home and away for each team
gol_casa = df.groupby('Home')['HomeScore'].sum()
gol_trasf = df.groupby('Away')['AwayScore'].sum()

# --- Goals conceded ---
# Home team concedes the away goals, and vice versa
gol_sub_casa = df.groupby('Home')['AwayScore'].sum()
gol_sub_trasf = df.groupby('Away')['HomeScore'].sum()

# Total goals scored and conceded per team
gol_tot = gol_casa + gol_trasf
gol_tot_sub = gol_sub_casa + gol_sub_trasf

# Build a clean DataFrame with goals for and against
df_gol = gol_tot.reset_index()
df_gol_sub = gol_tot_sub.reset_index()
df_gol.columns = ['Squadra', 'Gol_Totali']
df_gol_sub.columns = ['Squadra', 'Gol_Totali_subiti']

# Merge and compute goal difference
df_finale = pd.merge(df_gol, df_gol_sub, on='Squadra')
df_finale["differenza"] = df_finale['Gol_Totali'] - df_finale['Gol_Totali_subiti']

# --- Points calculation ---
# Determine match outcome using vectorized conditions
filtr1 = df['HomeScore'] == df['AwayScore']  # Draw
filtr2 = df['HomeScore'] > df['AwayScore']   # Home win

df['punti_home'] = np.where(filtr2, 3, np.where(filtr1, 1, 0))
df['punti_away'] = np.where(filtr2, 0, np.where(filtr1, 1, 3))

# Aggregate points per team (home and away separately, then merge)
puntic = df.groupby('Home')['punti_home'].sum().reset_index()
puntit = df.groupby('Away')['punti_away'].sum().reset_index()
puntic.columns = ['Squadra', 'Punti_Casa']
puntit.columns = ['Squadra', 'Punti_Trasferta']

df_punti = pd.merge(puntic, puntit, on='Squadra')
df_punti['Punti_Totali'] = df_punti['Punti_Casa'] + df_punti['Punti_Trasferta']

# Merge points into the main DataFrame and sort by standings
df_finale = pd.merge(df_finale, df_punti[['Squadra', 'Punti_Totali']], on='Squadra')
df_finale = df_finale.sort_values('Punti_Totali', ascending=False).reset_index(drop=True)

# --- Notable teams ---
migliore_difesa  = df_finale.loc[df_finale['Gol_Totali_subiti'].idxmin(), 'Squadra']
miglior_attacco  = df_finale.loc[df_finale['Gol_Totali'].idxmax(), 'Squadra']
peggiore_difesa  = df_finale.loc[df_finale['Gol_Totali_subiti'].idxmax(), 'Squadra']
peggiore_attacco = df_finale.loc[df_finale['Gol_Totali'].idxmin(), 'Squadra']

# --- Bar color scheme ---
# Gold/silver/bronze for top 3, red for relegated teams, blue for the rest
retrocesse = df_finale['Squadra'].tail(3).values
colori = []
for i, squadra in enumerate(df_finale['Squadra']):
    if squadra in retrocesse:
        colori.append('tomato')
    elif i == 0:
        colori.append('gold')
    elif i == 1:
        colori.append('silver')
    elif i == 2:
        colori.append('chocolate')
    else:
        colori.append('steelblue')

# --- Plot 1: League standings ---
figure1, ax1 = plt.subplots(figsize=(14, 7))
ax1.bar(df_finale['Squadra'], df_finale['Punti_Totali'], color=colori, edgecolor='black', linewidth=0.5)
ax1.set_title('Classifica Premier League 2024/25', fontsize=18, fontweight='bold', pad=15)
ax1.set_xlabel('Squadra', fontsize=12)
ax1.set_ylabel('Punti', fontsize=12)
ax1.tick_params(axis='x', rotation=45)
ax1.grid(axis='y', linestyle='--', alpha=0.5)
for i, v in enumerate(df_finale['Punti_Totali']):
    ax1.text(i, v + 0.5, str(int(v)), ha='center', fontsize=8)

# --- Plot 2: Goals scored ---
figure2, ax2 = plt.subplots(figsize=(14, 7))
ax2.bar(df_finale['Squadra'], df_finale['Gol_Totali'], color=colori, edgecolor='black', linewidth=0.5)
ax2.set_title('Gol Segnati Premier League 2024/25', fontsize=18, fontweight='bold', pad=15)
ax2.set_xlabel('Squadra', fontsize=12)
ax2.set_ylabel('Gol', fontsize=12)
ax2.tick_params(axis='x', rotation=45)
ax2.grid(axis='y', linestyle='--', alpha=0.5)
for i, v in enumerate(df_finale['Gol_Totali']):
    ax2.text(i, v + 0.5, str(int(v)), ha='center', fontsize=8)

# --- Plot 3: Goals conceded ---
figure3, ax3 = plt.subplots(figsize=(14, 7))
ax3.bar(df_finale['Squadra'], df_finale['Gol_Totali_subiti'], color=colori, edgecolor='black', linewidth=0.5)
ax3.set_title('Gol Subiti Premier League 2024/25', fontsize=18, fontweight='bold', pad=15)
ax3.set_xlabel('Squadra', fontsize=12)
ax3.set_ylabel('Gol Subiti', fontsize=12)
ax3.tick_params(axis='x', rotation=45)
ax3.grid(axis='y', linestyle='--', alpha=0.5)
for i, v in enumerate(df_finale['Gol_Totali_subiti']):
    ax3.text(i, v + 0.5, str(int(v)), ha='center', fontsize=8)

plt.tight_layout()
plt.show()