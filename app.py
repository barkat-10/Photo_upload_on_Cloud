from flask import Flask, render_template, request, redirect
import boto3
import pymysql
import os
from datetime import datetime

app = Flask(__name__)

S3_BUCKET = "photo-upload-app-s3"
REGION = "us-east-2"

RDS_HOST = "photo-upload-app-db.cvs6s8imqh33.us-east-2.rds.amazonaws.com"
RDS_USER = "admin"
RDS_PASSWORD = "Chandigarh2016"
RDS_DB = "photo-upload-app-db"


s3 = boto3.client("s3", region_name=REGION)

db = pymysql.connect(
    host=RDS_HOST,
    user=RDS_USER,
    password=RDS_PASSWORD,
    database=RDS_DB
)


@app.route("/", method=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        file = request.files["file"]

        if file:
            filename = file.filename

            s3.upload_fileobj(file, S3_BUCKET, filename)

            # Save metadata to RDS
            cursor = db.cursor()
            sql = """
            INSERT INTO images (filename, uploaded_at)
            VALUES (%s, %s)
            """
            cursor.execute(sql, (filename, datetime.now()))
            db.commit()

            return "Upload successful!"
        
    return render_template("upload.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)

    