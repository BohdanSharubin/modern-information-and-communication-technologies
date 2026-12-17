from datetime import datetime, timedelta
import requests
import pandas as pd

OUTPUT_CSV = "nbu_rates_2022.csv"

def fetch_and_save_csv(year=2022):
    start_date = datetime(year, 1, 1)
    end_date = datetime(year, 12, 31)
    current_date = start_date
    all_records = []

    print(f"[1/2] Завантаження даних НБУ за {year} рік...")
    
    while current_date <= end_date:
        date_str = current_date.strftime("%Y%m%d")
        url = f"https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?date={date_str}&json"
        
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                for item in response.json():
                    all_records.append({
                        "r030": item.get("r030"),
                        "txt": item.get("txt"),
                        "rate": item.get("rate"),
                        "cc": item.get("cc"),
                        "exchangedate": item.get("exchangedate")
                    })
        except Exception as e:
            print(f"Помилка за день {date_str}: {e}")
            
        current_date += timedelta(days=1)

    df = pd.DataFrame(all_records)
    df.to_csv(OUTPUT_CSV, index=False, encoding="utf-8-sig")
    print(f"Успішно збережено у файл: {OUTPUT_CSV}")

if __name__ == "__main__":
    fetch_and_save_csv()