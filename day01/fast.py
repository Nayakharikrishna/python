import boto3

from fastapi import FastAPI
from day01.cpu import get_system_detail

s3 = boto3.resource("s3")
app = FastAPI(title="system details")

@app.get("/metrics")

def metrics():
    """ 
    this shows the syastem info like CPU , Disk, Memory
    """
    return get_system_detail()

@app.get("/aws/s3")
def get_buckets():
    buckets = []
    for bucket in s3.buckets.all():
        buckets.append(bucket.name)

    return buckets
