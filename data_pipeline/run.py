import sys
from fetch_data import fetch_and_save_csv
from upload_to_s3 import upload_csv

def main():
    print("=== ЗАПУСК ПАЙПЛАЙНУ 1: Отримання та збереження даних ===")
    try:
        fetch_and_save_csv()
        upload_csv()
        print("=== ПАЙПЛАЙН 1 УСПІШНО ВИКОНАНО ===")
    except Exception as e:
        print(f"Критична помилка в Пайплайні 1: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()