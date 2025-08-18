# Serverless_Architecture_Cloud_Automation
---

Serverless_Architecture_Cloud_Automation repository, based on the repository contents (Automated_Instance_mgmt.py, EC2-Autotagging.py, s3bucketautomation.py, and s3bucketmonitor.py) and the overall project goal of using Boto3 and AWS Lambda for automation 

##  About

This repository demonstrates **AWS serverless automation** leveraging **Boto3 and AWS Lambda functions** for streamlined cloud resource management. Scripts included facilitate automation tasks such as instance management, EC2 resource tagging, and S3 bucket operations.

---

##  Architecture & Design

The solution embodies a **serverless, event-driven architecture**—AWS Lambda functions are triggered by events (e.g., S3 changes, schedules) and automate cloud infrastructure tasks. This model eliminates the need to manage servers or orchestration infrastructure, aligning with best practices in serverless design.

### Key Components
- **Lambda Functions** – Stateless code executing automation tasks.
  
- **Event Sources** – CloudWatch Events, S3 events, or manual invocation trigger automation.
  
- **AWS SDK (Boto3)** – Programmatic access to AWS services from Python.


---

##  Features & Use Cases

| Script | Functionality | Use Case |
|--------|---------------|----------|
| `Automated_Instance_mgmt.py` | Manages EC2 instances (start/stop, scaling logic) | Cost optimization and lifecycle control |
| `EC2-Autotagging.py` | Applies tags automatically to EC2 instances | Resource identification and governance |
| `s3bucketautomation.py` | Automates bucket setup (e.g., versioning, policies) | Standardized S3 provisioning |
| `s3bucketmonitor.py` | Monitors S3 buckets (usage, events) | Operational observability |

---

##  Repository Structure

.
├── Automated_Instance_mgmt.py # EC2 instance lifecycle automation
├── EC2-Autotagging.py # Auto-tagging logic for EC2
├── s3bucketautomation.py # S3 bucket creation/config
├── s3bucketmonitor.py # Monitoring and alerts for S3
├── .gitignore
└── README.md # This documentation



---

##  Prerequisites

- AWS account and IAM user with proper permissions (Lambda, EC2, S3, CloudWatch, etc.)  
- Python 3.8+ with `boto3` installed:  
  pip install boto3

-Since these lambda functions are running directly on AWS, so there may not be need to configure the local python setup and boto3 configuration

## Automated Instance Management 
1. Setup:

   - Create two EC2 instances.

   - Tag one of them as `Auto-Stop` and the other as `Auto-Start`.

2. Lambda Function Creation:

   - Set up an AWS Lambda function.

   - Ensure that the Lambda function has the necessary IAM permissions to describe, stop, and start EC2 instances.

3. Coding:

   - Using Boto3 in the Lambda function:

     - Detect all EC2 instances with the `Auto-Stop` tag and stop them.

     - Detect all EC2 instances with the `Auto-Start` tag and start them
    
Testing:
Manually invoke the Lambda function.

Confirm that the instance tagged `Auto-Stop` stops and the one tagged `Auto-Start` starts.

## Automated S3 Bucket Cleanup Using AWS Lambda
Automate the deletion of files older than 30 days in a specific S3 bucket.

1. S3 Setup:

   - Navigate to the S3 dashboard and create a new bucket.

   - Upload multiple files to this bucket, ensuring that some files are older than 30 days (you may need to adjust your system's date temporarily for this or use old files).

2. Lambda IAM Role:

   - In the IAM dashboard, create a new role for Lambda.

   - Attach the `AmazonS3FullAccess` policy to this role. (Note: For enhanced security in real-world scenarios, use more restrictive permissions.)

3. Lambda Function:

   - Navigate to the Lambda dashboard and create a new function.

   - Choose Python 3.x as the runtime.

   - Assign the IAM role created in the previous step.

   - Write the Boto3 Python script to:

     1. Initialize a boto3 S3 client.

     2. List objects in the specified bucket.

     3. Delete objects older than 30 days.

     4. Print the names of deleted objects for logging purposes.

4. Manual Invocation:(Testing)

   - After saving your function, manually trigger it.

   - Go to the S3 dashboard and confirm that only files newer than 30 days remain.

## Monitor Unencrypted S3 Buckets Using AWS Lambda and Boto3
Automate the detection of S3 buckets that don't have server-side encryption enabled

1. S3 Setup:

   - Navigate to the S3 dashboard and create a few buckets. Ensure that a couple of them don't have server-side encryption enabled.

2. Lambda IAM Role:

   - In the IAM dashboard, create a new role for Lambda.

   - Attach the `AmazonS3ReadOnlyAccess` policy to this role.

3. Lambda Function:

   - Navigate to the Lambda dashboard and create a new function.

   - Choose Python 3.x as the runtime.

   - Assign the IAM role created in the previous step.

   - Write the Boto3 Python script to:

     1. Initialize a boto3 S3 client.

     2. List all S3 buckets.

     3. Detect buckets without server-side encryption.

     4. Print the names of unencrypted buckets for logging purposes.

4. Manual Invocation:(Testing)

   - After saving your function, manually trigger it.

   - Review the Lambda logs to identify the buckets without server-side encryption.

## Auto-Tagging EC2 Instances on Launch Using AWS Lambda
automate the tagging of EC2 instances with the current date and a custom tag.

1. EC2 Setup:

   - Ensure you have the capability to launch EC2 instances.

2. Lambda IAM Role:

   - In the IAM dashboard, create a new role for Lambda.

   - Attach the `AmazonEC2FullAccess` policy to this role.

3. Lambda Function:

   - Navigate to the Lambda dashboard and create a new function.

   - Choose Python 3.x as the runtime.

   - Assign the IAM role created in the previous step.

   - Write the Boto3 Python script to:

     1. Initialize a boto3 EC2 client.

     2. Retrieve the instance ID from the event.

     3. Tag the new instance with the current date and another tag of your choice.

     4. Print a confirmation message for logging purposes.

4. CloudWatch Events:

   - Set up a CloudWatch Event Rule to trigger the EC2 instance launch event.

   - Attach the Lambda function as the target.

5. Testing:

   - Launch a new EC2 instance.

   - After a short delay, confirm that the instance is automatically tagged as specified.

---

Screenshots

Automated Instance.py
<img width="1190" height="296" alt="auto stop tag instance" src="https://github.com/user-attachments/assets/815553fe-c7bd-48e6-b46e-6f4d5552eb3d" />
<img width="985" height="702" alt="auto start tag instance" src="https://github.com/user-attachments/assets/f71dcdba-163f-4d30-a0fc-6a9493261f91" />
<img width="1532" height="522" alt="before triggering lambda function" src="https://github.com/user-attachments/assets/e95ceb4e-2296-4dee-b867-2f40e49fac00" />
<img width="1662" height="717" alt="instance status after lambda function triggered" src="https://github.com/user-attachments/assets/b1b8f608-db9e-4fb5-9bf2-80708fa0d897" />
<img width="1582" height="467" alt="logs of lambda function" src="https://github.com/user-attachments/assets/9f3c4625-cfe4-42f0-8fca-dbb742558f40" />
<img width="1563" height="645" alt="auto-stop instance running before lambda trigger" src="https://github.com/user-attachments/assets/d15135d2-cbd2-4c19-a5da-0302fbcd609e" />
<img width="1797" height="702" alt="stopping instance with auto-stop tag" src="https://github.com/user-attachments/assets/03067933-8c4c-4b48-89fa-501ebbe1959b" />
<img width="1007" height="680" alt="instance stopped after lambda func " src="https://github.com/user-attachments/assets/5194db5d-411f-46df-bcc7-34c165ebb8fb" />

---

S3bucketautomation.py
<img width="1487" height="712" alt="bucket before s3 mgmt lamdba func execution" src="https://github.com/user-attachments/assets/3224c859-8a32-467f-a13b-d8f420ef25da" />
<img width="1357" height="702" alt="bucket mgmt successful run" src="https://github.com/user-attachments/assets/636dc5b6-4cbc-4222-a859-fb6f025aef00" />

---
S3bucketmonitor.py
<img width="1333" height="713" alt="s3 IAM role rahul" src="https://github.com/user-attachments/assets/915ee0c6-c4fd-4831-bef2-19f0c2bc6251" />
<img width="1206" height="808" alt="unencrypted bucket monitor lambda successful" src="https://github.com/user-attachments/assets/253f1a43-3a62-4f7f-b647-e8c11edfe51a" />
<img width="1335" height="487" alt="unencrypted bucket output" src="https://github.com/user-attachments/assets/6d956468-3e98-4003-b9d6-c15f8b8051d9" />

---

EC2-Autotagging.py
<img width="1298" height="537" alt="before trigger auto tagg func" src="https://github.com/user-attachments/assets/46c67cf4-96be-4698-9185-e5b31c917807" />
<img width="1890" height="872" alt="event-bridge setup ec2 autotag rahul" src="https://github.com/user-attachments/assets/98629725-7b7a-4c7c-934b-66ab8b33e1eb" />
<img width="1527" height="646" alt="event bridge target" src="https://github.com/user-attachments/assets/66eafd44-c848-40b0-91c0-dce8e672e2dc" />
<img width="1642" height="782" alt="tagging done on ec2 instance" src="https://github.com/user-attachments/assets/ce24905b-edf8-4a67-a19f-1fd46ec5185c" />








