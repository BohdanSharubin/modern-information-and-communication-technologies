import pandas as pd
import matplotlib.pyplot as plt

INPUT_CSV = "downloaded_nbu_rates_2022.csv"
OUTPUT_CHART = "usd_eur_2022.png"

def create_chart():
    print("[2/3] Побудова графіка для USD та EUR...")
    df = pd.read_csv(INPUT_CSV)
    
    # Фільтрація валют
    df_filtered = df[df['cc'].isin(['USD', 'EUR'])].copy()
    df_filtered['date'] = pd.to_datetime(df_filtered['exchangedate'], format='%d.%m.%Y')
    df_filtered = df_filtered.sort_values('date')

    usd_df = df_filtered[df_filtered['cc'] == 'USD']
    eur_df = df_filtered[df_filtered['cc'] == 'EUR']

    plt.figure(figsize=(12, 6))
    plt.plot(usd_df['date'], usd_df['rate'], label='USD (Долар США)', color='#1f77b4', linewidth=2)
    plt.plot(eur_df['date'], eur_df['rate'], label='EUR (Євро)', color='#2ca02c', linewidth=2)

    plt.title('Курс UAH до USD та EUR за 2022 рік', fontsize=14)
    plt.xlabel('Дата', fontsize=12)
    plt.ylabel('Курс (UAH)', fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.legend(loc='upper left')
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig(OUTPUT_CHART, dpi=300)
    plt.close()
    print(f"Графік збережено локально як: {OUTPUT_CHART}")

if __name__ == "__main__":
    create_chart()