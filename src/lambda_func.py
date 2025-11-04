# Creating Lambdas with the Console

import random
import boto3
from datetime import datetime, timezone

# S3 bucket
s3 = boto3.client('s3', 'eu-west-2')
bucket_name = 'roll_dice_log'

# Function to upload dice roll log file to bucket
def upload_log_file(content, bucket, key):
    s3.put_object(Bucket=bucket, Key=key, Body=content)

# Lambda function roll_dice
def lambda_handler(event, context):
    dice_type = event["dice_type"]
    count = event["dice_count"]
    result = []

    for i in range(count):
        roll = random.randint(1, int(dice_type[1:]))
        result.append(roll)
    
    timestamp = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    content = f"{timestamp}: {result}"
    key = f"dice_rolla_{timestamp}.txt"

    upload_log_file(content, bucket_name, key)

    return {'dice_count': result}
