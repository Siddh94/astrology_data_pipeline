import pandas as pd
import boto3
import json
import uuid
from datetime import datetime
from config import AWS_ACCESS_KEY, AWS_SECRET_KEY, S3_BUCKET, REGION

def upload_to_s3(json_data, couple_id):
    s3 = boto3.client(
        's3',
        aws_access_key_id=AWS_ACCESS_KEY,
        aws_secret_access_key=AWS_SECRET_KEY,
        region_name=REGION
    )
    timestamp = datetime.utcnow().strftime('%Y%m%dT%H%M%SZ')
    filename = f"couples/{couple_id}_{timestamp}.json"
    
    s3.put_object(Body=json.dumps(json_data), Bucket=S3_BUCKET, Key=filename)
    
    return f"s3://{S3_BUCKET}/{filename}"

def process_csv(file_path):
    df = pd.read_csv(file_path)
    urls = []
    
    for idx, row in df.iterrows():
        couple_id = uuid.uuid4().hex[:8]
        couple_data = {
            "name": row["Name"],
            "dob": row["DOB"],
            "birth_time": row["Birth_Time"],
            "birth_place": row["Birth_Place"]
        }
        
        url = upload_to_s3(couple_data, couple_id)
        urls.append(url)
    
    df["storage_url"] = urls
    df.to_csv("updated_couples.csv", index=False)
    print("[✅] Updated CSV saved as `updated_couples.csv`")

if __name__ == "__main__":
    process_csv("couples.csv")
