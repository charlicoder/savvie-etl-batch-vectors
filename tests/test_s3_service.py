import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import unittest
from unittest.mock import patch
import boto3
import json
from moto import mock_aws
from lib.s3_service import S3Service
from dotenv import load_dotenv


class Config:
    SOURCE_BUCKET = "test-source-bucket"
    DESTINATION_BUCKET = "test-destination-bucket"


class TestS3Service(unittest.TestCase):
    @mock_aws
    def setUp(self):
        load_dotenv()

        self.mock_aws = mock_aws()
        self.mock_aws.start()

        self.conf = Config()
        self.s3_service = S3Service(self.conf)
        self.s3 = boto3.client("s3")

        # Create mock buckets
        self.s3.create_bucket(Bucket=self.conf.SOURCE_BUCKET)
        self.s3.create_bucket(Bucket=self.conf.DESTINATION_BUCKET)

    def tearDown(self):
        self.mock_aws.stop()

    @mock_aws
    def test_list_bucket_files(self):
        files = ["file1.txt", "file2.txt", "file3.txt"]
        for file in files:
            self.s3.put_object(
                Bucket=self.conf.SOURCE_BUCKET, Key=file, Body=b"Test content"
            )

        result = self.s3_service.list_files()
        self.assertEqual(sorted(result), sorted(files))

    @mock_aws
    def test_download_sg_products_files_from_s3(self):
        source_key = "testfile.txt"
        self.s3.put_object(
            Bucket=self.conf.SOURCE_BUCKET, Key=source_key, Body=b"Test content"
        )

        download_path = self.s3_service.download_file(source_key)
        self.assertTrue(download_path.endswith("testfile.txt"))

        with open(download_path, "rb") as f:
            content = f.read()
        self.assertEqual(content, b"Test content")

    @mock_aws
    def test_download_sg_products_files_from_s3_with_delete(self):
        source_key = "testfile.txt"
        self.s3.put_object(
            Bucket=self.conf.SOURCE_BUCKET, Key=source_key, Body=b"Test content"
        )

        download_path = self.s3_service.download_file(
            source_key, delete_source_file=True
        )
        self.assertTrue(download_path.endswith("testfile.txt"))

        with open(download_path, "rb") as f:
            content = f.read()
        self.assertEqual(content, b"Test content")

        # Check if the file is deleted from S3
        response = self.s3.list_objects_v2(Bucket=self.conf.SOURCE_BUCKET)
        self.assertNotIn("Contents", response)

    @mock_aws
    def test_upload_product_vectors_to_source(self):
        source_key = "sourcefile.gz"
        vector_data = {"vector": [1, 2, 3]}

        self.s3_service.upload_vector_file(source_key, vector_data)

        destination_key = "sourcefile"
        obj = self.s3.get_object(
            Bucket=self.conf.DESTINATION_BUCKET, Key=destination_key
        )
        uploaded_content = json.loads(obj["Body"].read().decode("utf-8"))
        self.assertEqual(uploaded_content, vector_data)


if __name__ == "__main__":
    unittest.main()
