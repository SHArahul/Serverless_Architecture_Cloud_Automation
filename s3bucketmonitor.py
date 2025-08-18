import json
import boto3
from botocore.exceptions import ClientError

s3 = boto3.client("s3")

def lambda_handler(event, context):
    unencrypted = []
    skipped = []
    checked = 0

    # List all buckets
    try:
        resp = s3.list_buckets()
        buckets = resp.get("Buckets", [])
    except ClientError as e:
        print(f"ERROR: Unable to list buckets: {e}")
        return {
            "statusCode": 500,
            "body": json.dumps({"error": "Unable to list buckets", "details": str(e)}),
        }

    # Check each bucket's default encryption
    for b in buckets:
        name = b.get("Name")
        if not name:
            continue

        checked += 1

        try:
            enc = s3.get_bucket_encryption(Bucket=name)
            ssec = enc.get("ServerSideEncryptionConfiguration", {})
            rules = ssec.get("Rules", [])

            # Rules is a list; if empty, treat as unencrypted
            if not isinstance(rules, list) or len(rules) == 0:
                unencrypted.append(name)
                print(f"UNENCRYPTED (no rules): {name}")
                continue

            # Use the first rule (most buckets have a single rule)
            rule0 = rules[0] or {}
            by_default = rule0.get("ApplyServerSideEncryptionByDefault", {}) or {}
            algo = by_default.get("SSEAlgorithm")
            kms_key = by_default.get("KMSMasterKeyID")

            print(f"ENCRYPTED: {name} (Algo={algo}, KMSKey={kms_key})")

        except ClientError as e:
            code = e.response.get("Error", {}).get("Code")
            # No default encryption is configured
            if code in ("ServerSideEncryptionConfigurationNotFoundError", "404"):
                unencrypted.append(name)
                print(f"UNENCRYPTED (no default SSE): {name}")
            else:
                skipped.append({"bucket": name, "error": code})
                print(f"SKIPPED {name}: {code}")

    # Summary
    if unencrypted:
        print("Buckets without default SSE:", ", ".join(unencrypted))
    else:
        print("All checked buckets have default SSE configured.")

    result = {
        "checked_buckets": checked,
        "unencrypted_buckets": unencrypted,
        "unencrypted_count": len(unencrypted),
        "skipped_buckets": skipped,
    }
    return {"statusCode": 200, "body": json.dumps(result)}
