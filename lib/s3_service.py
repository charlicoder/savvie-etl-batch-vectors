import boto3
import gzip
import io
import json
import os
import shutil
from botocore.exceptions import NoCredentialsError


class S3Service:
    def __init__(self, conf):
        self.conf = conf
        self.source_bucket = conf.get("source_bucket")
        self.dest_bucket = conf.get("dest_bucket")
        self.tmp_dir = conf.get("tmp_dir")

        if conf.get("is_local_env"):
            if self.conf.get("aws_profile"):
                print(
                    f"Using AWS profile: {self.conf.get('aws_profile')} to access S3 resources"
                )
                session = boto3.Session(profile_name=self.conf.get("aws_profile"))
            else:
                print("Using AWS access credentials to access S3 resources")
                session = boto3.Session(
                    aws_access_key_id=self.conf.get("aws_access_key_id"),
                    aws_secret_access_key=self.conf.get("aws_secret_access_key"),
                    region_name=self.conf.get("aws_region"),
                )
            self.s3 = session.client("s3")
        else:
            session = boto3.Session()
            self.s3 = session.client("s3")

    def list_files(self):
        response = self.s3.list_objects_v2(Bucket=self.source_bucket)
        keys = []
        if "Contents" in response:
            for obj in response["Contents"]:
                keys.append(obj["Key"])
        else:
            print(f"No files found in bucket: {self.source_bucket}")

        return keys

    def download_file(self, source_key):
        download_path = f"{self.tmp_dir}/{source_key.split('/')[-1]}"
        self.s3.download_file(self.source_bucket, source_key, download_path)

        if self.conf.get("delete_source_file"):
            self.s3.delete_object(Bucket=self.source_bucket, Key=source_key)
            print(f"File '{source_key}' deleted successfully.")
        return download_path

    def upload_vector_file(self, source_key, vector_data):

        outFile = "\n".join([json.dumps(vector) for vector in vector_data])
        buffer = io.BytesIO()

        # Compress the result using gzip
        with gzip.GzipFile(fileobj=buffer, mode="w") as gz_file:
            gz_file.write(outFile.encode("utf-8"))

        # Seek to the beginning of the stream
        buffer.seek(0)

        try:
            # Upload the gzip file to S3
            self.s3.put_object(
                Bucket=self.dest_bucket, Key=source_key, Body=buffer.getvalue()
            )
            print(
                f"Successfully uploaded '{source_key}' to: '{self.dest_bucket}/{source_key}'"
            )
        except NoCredentialsError:
            print("Credentials not available")

        file_path = f"{self.tmp_dir}/{source_key}"
        if os.path.exists(file_path):
            os.remove(file_path)
