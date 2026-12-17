import boto3
from botocore.exceptions import ClientError

BUCKET_NAME = "test-backet-for-labs"
LOCAL_CHART = "usd_eur_2022.png"
S3_CHART_KEY = "charts/usd_eur_2022.png"

def upload_chart():
    print(f"[3/3] Вивантаження графіка {LOCAL_CHART} на S3...")
    s3_client = boto3.client('s3')
    
    try:
        s3_client.upload_file(LOCAL_CHART, BUCKET_NAME, S3_CHART_KEY)
        print(f"Графік завантажено у s3://{BUCKET_NAME}/{S3_CHART_KEY}")
    except ClientError as e:
        print(f"Помилка завантаження графіка на S3: {e}")

if __name__ == "__main__":
    upload_chart()