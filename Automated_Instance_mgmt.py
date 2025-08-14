# Import required libraries
import json
import boto3

# Lambda function to automate EC2 instance management based on tags
def lambda_handler(event, context):
    # Create an EC2 client using boto3
    ec2 = boto3.client('ec2')

    # Find all stopped instances with the tag 'Action: Auto-Start'
    auto_start_instances = ec2.describe_instances(
        Filters=[
            {
                'Name': 'instance-state-name',
                'Values': ['stopped']
            },
            {
                'Name': 'tag:Action',
                'Values': ['Auto-Start']
            }
        ]
    )

    # Collect instance IDs to start
    start_instance_ids = []
    for reservation in auto_start_instances['Reservations']:
        for instance in reservation['Instances']:
            start_instance_ids.append(instance['InstanceId'])

    # Start instances if any are found
    if start_instance_ids:
        print(f"Starting instances: {start_instance_ids}")
        ec2.start_instances(InstanceIds=start_instance_ids)

    # Find all running instances with the tag 'Action: Auto-Stop'
    auto_stop_instances = ec2.describe_instances(
        Filters=[
            {
                'Name': 'instance-state-name',
                'Values': ['running']
            },
            {
                'Name': 'tag:Action',
                'Values': ['Auto-Stop']
            }
        ]
    )

    # Collect instance IDs to stop
    stop_instance_ids = []
    for reservation in auto_stop_instances['Reservations']:
        for instance in reservation['Instances']:
            stop_instance_ids.append(instance['InstanceId'])

    # Stop instances if any are found
    if stop_instance_ids:
        print(f"Stopping instances: {stop_instance_ids}")
        ec2.stop_instances(InstanceIds=stop_instance_ids)

    return {
        'statusCode': 200,
        'body': 'EC2 operations completed.'
    }
