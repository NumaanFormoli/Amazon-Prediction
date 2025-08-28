#!/bin/bash

BUCKET_NAME=$1

# Main categories from 2023 dataset
categories=(
    "Software"
    "Electronics"
    "Books"
    "Musical_Instruments"
    "Digital_Music"
    "Video_Games"
    "Office_Products"
    "Home_and_Kitchen"
)

# Create folder structure
for category in "${categories[@]}"; do
    echo "Creating structure for $category..."
    # Raw reviews and metadata
    aws s3api put-object --bucket $BUCKET_NAME --key data/raw/reviews/$category/
    aws s3api put-object --bucket $BUCKET_NAME --key data/raw/metadata/$category/
    # Processed data layers
    aws s3api put-object --bucket $BUCKET_NAME --key data/bronze/$category/
    aws s3api put-object --bucket $BUCKET_NAME --key data/silver/$category/
    aws s3api put-object --bucket $BUCKET_NAME --key data/gold/$category/
done

# Model and MLflow directories
aws s3api put-object --bucket $BUCKET_NAME --key models/staging/
aws s3api put-object --bucket $BUCKET_NAME --key models/production/
aws s3api put-object --bucket $BUCKET_NAME --key mlflow/artifacts/
aws s3api put-object --bucket $BUCKET_NAME --key logs/

echo "S3 structure created successfully!"
