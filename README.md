# Astrology Data Pipeline

This script processes a CSV of couple birth details, serializes each entry to JSON, uploads it to AWS S3 (or compatible storage), and updates the CSV with the URL.

## 🔧 Requirements

- Python 3.8+
- AWS Account or MinIO setup

## 📦 Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
