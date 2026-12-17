import boto3
from botocore.exceptions import ClientError

BUCKET_NAME = "test-backet-for-labs"
LOCAL_CSV = "nbu_rates_2022.csv"
S3_KEY = "data/nbu_rates_2022.csv"

def upload_csv():
    print(f"[2/2] Вивантаження {LOCAL_CSV} на S3...")
    s3_client = boto3.client('s3')
    
    try:
        s3_client.upload_file(LOCAL_CSV, BUCKET_NAME, S3_KEY)
        print(f"Файл завантажено у s3://{BUCKET_NAME}/{S3_KEY}")
    except ClientError as e:
        print(f"Помилка завантаження на S3: {e}")

if __name__ == "__main__":
    upload_csv()