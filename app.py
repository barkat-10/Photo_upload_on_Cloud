from flask import Flask, request, render_template
import boto3
import os

app = Flask(__name__)

# AWS S3 config
S3_BUCKET = 'photo-upload-app-s3'
s3 = boto3.client('s3')  # Uses the EC2 IAM role credentials automatically

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return "No file part"
    file = request.files['file']
    if file.filename == '':
        return "No selected file"
    
    # Upload to S3
    s3.upload_fileobj(file, S3_BUCKET, file.filename)
    return f"Uploaded {file.filename} successfully!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80)
