import json
import boto3
from botocore.exceptions import ClientError

s3 = boto3.client("s3")

BUCKET_NAME = "rahulsh-s3"  

def lambda_handler(event, context):
    bucket_name = BUCKET_NAME 

    #verify the bucket exists and is accessible
    try:
        s3.head_bucket(Bucket=bucket_name)
    except ClientError as e:
        return {
            "statusCode": 404,
            "body": json.dumps({
                "error": f"Bucket not accessible or does not exist: {bucket_name}",
                "details": str(e),
            }),
        }

    lifecycle_rules = [
        {
            "ID": "expire-all-after-30-days",
            "Status": "Enabled",
            # Empty filter applies to all objects in the bucket
            "Filter": {},
            "Expiration": {"Days": 30},
        }
    ]

    try:
        s3.put_bucket_lifecycle_configuration(
            Bucket=bucket_name,
            LifecycleConfiguration={"Rules": lifecycle_rules},
        )
        return {
            "statusCode": 200,
            "body": json.dumps(
                {"message": f"Applied lifecycle configuration to {bucket_name}"}
            ),
        }
    except ClientError as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)}),
        }