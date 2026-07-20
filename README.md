# AWS Cost & Usage Tracker Dashboard

A serverless automation that tracks daily AWS spend and visualizes it on a custom-built dashboard — built after getting an unexpected AWS bill with no clear way to see what caused it.

Every day, a scheduled Lambda function pulls cost data from AWS Cost Explorer, stores it in DynamoDB, and a Flask dashboard renders it as a clean, readable spend history — so surprises in the AWS bill don't happen again.

## Why I built this

While working on a previous project, I got hit with an unexpected AWS charge and had no quick way to see which service caused it. Instead of just fixing it manually, I built this to track spend automatically going forward.

## Architecture

```
EventBridge (daily schedule)
        ↓
   Lambda function
        ↓
AWS Cost Explorer API  →  pulls yesterday's cost, grouped by service
        ↓
   DynamoDB table  →  stores each (Date, Service, Cost) record
        ↓
  Flask dashboard  →  reads DynamoDB, renders charts + ledger table
```

## AWS Services Used

| Service | Purpose |
|---|---|
| **AWS Lambda** | Runs the daily cost-pulling logic |
| **Amazon EventBridge** | Triggers the Lambda automatically once a day |
| **AWS Cost Explorer API** | Source of the actual billing/usage data |
| **Amazon DynamoDB** | Stores historical daily spend, grouped by service |
| **IAM** | Least-privilege execution role for the Lambda (Cost Explorer read, DynamoDB write, CloudWatch Logs only) |

## Tech Stack

- **Backend:** Python, Flask, Boto3
- **Frontend:** HTML, CSS, Chart.js
- **Infra:** AWS (Lambda, EventBridge, DynamoDB, IAM, Cost Explorer)

## Features

- Automatic daily cost collection — zero manual steps once deployed
- Daily spend trend chart
- Cost breakdown by AWS service (donut chart)
- Today vs. yesterday spend comparison with percent change
- Recent entries ledger table
- Clean, dark "financial ledger" UI design

## Screenshots

*(Add your dashboard screenshot here)*

## Setup

### 1. AWS side
1. Create a DynamoDB table `CostTrackerHistory` with partition key `Date` (String) and sort key `Service` (String)
2. Create an IAM role for Lambda with permissions for `ce:GetCostAndUsage`, `dynamodb:PutItem`/`Query`, and CloudWatch Logs
3. Deploy the Lambda function (pulls Cost Explorer data and writes to DynamoDB)
4. Create an EventBridge rule to trigger the Lambda daily

### 2. Local dashboard
```bash
git clone https://github.com/maahiraab-cmyk/aws-cost-tracker-dashboard.git
cd aws-cost-tracker-dashboard
python -m venv venv
venv\Scripts\activate      # Windows
pip install flask boto3
aws configure               # your own AWS credentials
python app.py
```
Visit `http://127.0.0.1:5000`

> Note: This dashboard reads live data from **your own AWS account** via your local AWS credentials. It is not a public/hosted site — each person running it needs their own AWS setup (DynamoDB table + populated cost history) to see data.

## What I learned

- Working with the AWS Cost Explorer API and its date-range/grouping quirks
- Building scheduled serverless automation with EventBridge + Lambda
- Structuring least-privilege IAM policies per service
- Reading/writing structured data in DynamoDB from Python (Boto3)
- Building a full-stack dashboard (Flask + Chart.js) styled with a custom design system

## Author

**Maahiraa Begum**
Graphic Designer & Digital Marketing Professional, building toward AWS Solutions Architect
[LinkedIn](https://linkedin.com/in/maahiraa-begum-376043388) · [Behance](https://behance.net/maahiraabegum)
