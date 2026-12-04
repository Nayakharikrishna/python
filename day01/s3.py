import boto3

# s3 = boto3.resource("s3")

# for bucket in s3.buckets.all():
#     if "mnn" in bucket.name:
#         print(bucket.name)

s3 = boto3.client("s3")

file_name = "/home/hari/Desktop/Demo/Python/day01/fast.py"
bucket = "sspythhomnn"
object_name = "fast.api"

response = s3.upload_file(file_name,bucket,object_name)

def upload_to_s3(fil_name,bucket,object_name):
    response = s3.upload_file(file_name,bucket,object_name)


    return response.json()

