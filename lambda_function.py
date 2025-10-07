import boto3
import logging
from datetime import datetime
from PIL import Image
from io import BytesIO

# Configure logging (CloudWatch)
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# AWS resources
s3 = boto3.client('s3')
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('ImageMetadata')

def lambda_handler(event, context):
    for record in event['Records']:
        bucket_name = record['s3']['bucket']['name']
        object_key = record['s3']['object']['key']
        
        # image download
        response = s3.get_object(Bucket=bucket_name, Key=object_key)
        image_content = response['Body'].read()
        image = Image.open(BytesIO(image_content))
        
        # Resize/compressing of image
        image = image.resize((800, 800))
        output_buffer = BytesIO()
        image.save(output_buffer, format='JPEG', quality=80)
        
        # Saving`` processed image
        processed_bucket = 'processed-images-storing'
        s3.put_object(
            Bucket=processed_bucket,
            Key=object_key,
            Body=output_buffer.getvalue(),
            ContentType='image/jpeg'
        )
        
        # Metadata
        file_size = len(output_buffer.getvalue())
        processed_time = datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S UTC')
        
        # Store metadata in DynamoDB
        table.put_item(Item={
            'FileName': object_key,
            'Size': file_size,
            'ProcessedTime': processed_time
        })
        
        # Log the same metadata to CloudWatch
        logger.info(f"Processed File: {object_key}, Size: {file_size} bytes, ProcessedTime: {processed_time}")
