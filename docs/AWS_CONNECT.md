# AWS Connect in local Docker container

To authenticate Boto3 running in a local Docker container, you have a few options:

## 1. Use AWS Credentials from Environment Variables [1]

- Set the AWS credentials as environment variables in your Docker container using the `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, and `AWS_REGION` environment variables. [2]
- Boto3 will automatically pick up these environment variables and use them for authentication.

## 2. Use AWS Credentials from a Shared Credentials File

- Create an AWS credentials file (e.g., `~/.aws/credentials`) on the host machine and mount it into the Docker container.
- Boto3 will automatically look for the credentials file in the default location and use the configured profile.

## 3. Use an IAM Role for the Docker Container

- If your Docker container is running on an Amazon EC2 instance, you can attach an IAM role to the instance. [3]
- Boto3 will automatically use the credentials provided by the IAM role, without the need to explicitly configure credentials.

## 4. Use AWS Secrets Manager or AWS Systems Manager Parameter Store

- Store your AWS credentials securely in AWS Secrets Manager or AWS Systems Manager Parameter Store.
- Retrieve the credentials from the secure storage and use them in your Boto3 code.

Here's an example of how to use AWS credentials from environment variables in a Boto3 script running in a Docker container:

```python
import boto3
import os

# Fetch AWS credentials from environment variables
aws_access_key_id = os.getenv('AWS_ACCESS_KEY_ID')
aws_secret_access_key = os.getenv('AWS_SECRET_ACCESS_KEY')
aws_region = os.getenv('AWS_REGION')

# Create a Boto3 session and client
session = boto3.Session(
    aws_access_key_id=aws_access_key_id,
    aws_secret_access_key=aws_secret_access_key,
    region_name=aws_region
)

# Use the Boto3 client to interact with AWS services
s3 = session.client('s3')
# Add your S3 operations here
```

Remember to set the appropriate environment variables in your Docker container for this code to work correctly.

[1] Private registry authentication in Amazon ECR - Amazon ECR  
[docs.aws.amazon.com > AmazonECR > latest > ... > registry_auth.html](https://docs.aws.amazon.com/AmazonECR/latest/userguide/registry_auth.html)

[2] Pulling the Amazon Linux container image - Amazon ECR
[docs.aws.amazon.com > AmazonECR > latest > ... > amazon_linux_container_image.html](https://docs.aws.amazon.com/AmazonECR/latest/userguide/amazon_linux_container_image.html)

[3] Configuring Amazon ECS container instances for private Docker images - Amazon Elastic Container Service
[docs.aws.amazon.com > AmazonECS > latest > ... > private-auth-container-instances.html](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/private-auth-container-instances.html)
