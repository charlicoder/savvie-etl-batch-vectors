import logging
import boto3

from lib.config import Config
from lib.s3_service import S3Service

# logging.basicConfig(format="%(asctime)s %(message)s", level=logging.DEBUG)
# logging.basicConfig(format="%(asctime)s %(message)s", level=logging.INFO)
# logging.basicConfig(format="%(asctime)s %(message)s", level=logging.ERROR)

try:
    c = Config()
except ValueError as e:
    logging.error(e)
    exit(1)

conf = c.get_conf()
# print(conf)
# print(f"SOURCE_BUCKET: {c.get('source_bucket')}")
# print(f"tmp_dir: {c.tmp_dir}")

# print(f"delete_source_file: {c.delete_source_file}")
# print(f"delete_source_file: {c.get('delete_source_file')}")
# c.delete_source_file = True
# print(f"delete_source_file: {c.delete_source_file}")
# print(f"delete_source_file: {c.get('delete_source_file')}")

try:
    s3 = S3Service(c)
except ValueError as e:
    logging.error(e)
    exit(1)

keys = s3.list_files()
print(f"keys[0]: {keys[0]}")

path = s3.download_file(keys[0])
print(path)

# s3.upload_product_vectors_to_source(path, [{"key": "value"}])
