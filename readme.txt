IMAGE PROCESSOR USING AWS


Task Overview
----------------
An AWS Lambda-based solution to automatically resize and compress images uploaded to S3 while logging metadata to DynamoDB and CloudWatch. 
This task is designed for scalable applications that require automated image handling with monitoring and logging.

Technologies Used
-----------------
- Python
- AWS Lambda
- Amazon S3
- Amazon DynamoDB
- CloudWatch
- Pillow (Python Imaging Library)

Setup Instructions
------------------
1. Clone the repository:
   git clone <your-repo-url>
   cd <repository-folder>

2. Install dependencies locally (optional for testing):
   pip install -r requirements.txt -t .

3. Zip the Lambda code for deployment:
   zip -r ImageProcessor.zip .

4. Create DynamoDB table:
   - Table Name: ImageMetadata
   - Primary Key: FileName (String)

5. Create S3 buckets:
   - Input Bucket: raw-images-storing
   - Output Bucket: processed-images-storing

6. Deploy Lambda function:
   - Upload ImageProcessor.zip via AWS Console or CLI
   - Set runtime to Python 3.9+
   - Configure IAM Role with S3, DynamoDB, and CloudWatch permissions

7. Configure S3 Trigger:
   - Trigger Lambda on PUT events in the input bucket

8. Test the project:
   - Upload a test image to the input S3 bucket
   - Check CloudWatch logs for processing metadata
   - Verify the processed image in the output bucket
   - Verify metadata in DynamoDB
