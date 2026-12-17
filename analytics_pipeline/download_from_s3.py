import boto3
from botocore.exceptions import ClientError

BUCKET_NAME = "test-backet-for-labs"
S3_KEY = "data/nbu_rates_2022.csv"
DOWNLOADED_CSV = "downloaded_nbu_rates_2022.csv"

def download_csv():
    print(f"[1/3] Завантаження CSV з S3 s3://{BUCKET_NAME}/{S3_KEY}...")
    s3_client = boto3.client('s3')
    
    try:
        s3_client.download_file(BUCKET_NAME, S3_KEY, DOWNLOADED_CSV)
        print(f"Файл успішно скачано локально як: {DOWNLOADED_CSV}")
    except ClientError as e:
        print(f"Помилка завантаження з S3: {e}")
        raise

if __name__ == "__main__":
    download_csv()