import sys
from download_from_s3 import download_csv
from generate_charts import create_chart
from upload_chart_to_s3 import upload_chart

def main():
    print("=== ЗАПУСК ПАЙПЛАЙНУ 2: Візуалізація та аналітика ===")
    try:
        download_csv()
        create_chart()
        upload_chart()
        print("=== ПАЙПЛАЙН 2 УСПІШНО ВИКОНАНО ===")
    except Exception as e:
        print(f"Критична помилка в Пайплайні 2: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()