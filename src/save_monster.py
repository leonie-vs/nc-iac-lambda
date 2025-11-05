import requests
import boto3
from botocore.exceptions import ClientError
from datetime import datetime, timezone

# S3 bucket
s3 = boto3.client('s3', 'eu-west-2')
bucket_name = 'roll-dice-log'

# Function to upload monster file to bucket
def upload_log_file(content, bucket, key):
    try: 
        s3.head_object(Bucket=bucket, Key=key)
        print(f"A monster with this name already exists in {key}!")
        return
    except ClientError as e:
        s3.put_object(Bucket=bucket, Key=key, Body=content)

# Lambda handler function save_monster
def lambda_handler(event, context):
    timestamp = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    monster_name = event["monster"]
    response = requests.get(f'https://www.dnd5eapi.co/api/2014/monsters/{monster_name}')
    if response.status_code == 200:
        monster = response.json()
        content = f"{timestamp}: {monster}"
        key = f"{monster_name}.txt"
        upload_log_file(content, bucket_name, key)
        return monster
    else:
        content = f"{timestamp}: This monster does not exist!"
        key = f"save_monster_{timestamp}.txt"
        upload_log_file(content, bucket_name, key)
        return f"Monster not found"


