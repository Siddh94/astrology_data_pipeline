
# 🔮 Astrology Data Storage & Processing Pipeline

This project is a simple data pipeline for processing couples' birth data used in astrology. It reads a CSV file, serializes each row into a structured JSON format, uploads the JSON to a cloud bucket (AWS S3 by default), and adds the storage URL back into the CSV.

---

## ✅ Features

- 🔍 Parses CSV input (e.g., Name, DOB, Birth Time, Birth Place)
- 📦 Converts each couple’s data into a JSON object
- ☁️ Uploads JSON files to AWS S3 (or alternative MinIO setup)
- 🔗 Updates CSV with `storage_url` for future access
- 🐍 Built with Python and Pandas

---

## 📁 Directory Structure

```
astrology_data_pipeline/
├── main.py              # Main script to run the pipeline
├── config.py            # Loads configuration from .env
├── couples.csv          # Input file with couples' data
├── updated_couples.csv  # Output file with uploaded URLs
├── requirements.txt     # Python dependencies
├── .env                 # Your environment secrets (NOT shared)
└── README.md            # This file
```

---

## ⚙️ Requirements

- Python 3.8 or higher
- AWS S3 Bucket (already created)
- IAM credentials with `PutObject` and `GetObject` permissions

---

## 🚀 Setup Instructions

### 1. Clone the Repository

```bash
git clone <your_repo_url>
cd astrology_data_pipeline
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up `.env`

Create a file named `.env` in the project root with the following content:

```env
AWS_ACCESS_KEY=your_aws_access_key
AWS_SECRET_KEY=your_aws_secret_key
S3_BUCKET=your_bucket_name
AWS_REGION=ap-south-1
```

Make sure your S3 bucket already exists.

---

## 📥 Input CSV Format

Your `couples.csv` should look like this:

```csv
Name,DOB,Birth_Time,Birth_Place
John & Jane,1990-01-01,12:00,New York
Ram & Sita,1989-07-15,06:30,Varanasi
```

Each row represents one couple’s data.

---

## 🧠 How It Works

Run the pipeline using:

```bash
python main.py
```
