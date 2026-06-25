# Personal Expense Tracker — Serverless on AWS

A real, working expense tracker built entirely on Amazon Web Services using **six AWS services and zero managed servers**. Enter your income, log your expenses, and get an automatic email alert the moment your spending crosses 80% of your budget.

Built as a learning project to bridge cloud project-management thinking with personal finance — and to genuinely understand how serverless pieces fit together, not just diagram them.

---

## What it does

1. You enter your total income.
2. You add expenses by name and cost.
3. The maths runs **in the cloud** (not in your browser) and returns what you've spent and what's left.
4. When spending reaches **80% of income**, an alert email is sent automatically.

---

## Architecture

![Architecture diagram](assets/architecture.png)

The app is six AWS services, each doing one job — easiest to picture as a small restaurant:

| Service | Role | What it does |
|---|---|---|
| **S3** | The shop window | Hosts and serves the web form |
| **API Gateway** | The front desk | Receives requests and checks them |
| **Lambda** | The chef | Runs the maths, only while handling a request |
| **DynamoDB** | The record book | Stores income, expenses, and balance |
| **SNS** | The postman | Sends the 80% alert email |
| **CloudFront** | *(optional)* Faster delivery + HTTPS | Skippable for personal use |

**Request flow:** browser form → API Gateway → Lambda → DynamoDB (and SNS if over 80%) → answer returns to the screen.

---

## What's in this repo

```
PersonalExpenseTracker/
├── frontend/
│   └── index.html          The web form (mocha/latte themed)
├── lambda/
│   └── lambda_function.py   The cloud logic
├── assets/
│   └── architecture.png     The architecture diagram
├── docs/
│   └── AWS_Expense_Tracker_Guide.docx   Full beginner build guide
└── README.md
```

---

## Build it yourself (quick version)

A complete, beginner-friendly walkthrough — with troubleshooting for every error — lives in [`docs/AWS_Expense_Tracker_Guide.docx`](docs/AWS_Expense_Tracker_Guide.docx). The short version:

1. **DynamoDB** — create a table named `ExpenseTracker` with partition key `userId` (String).
2. **SNS** — create a Standard topic `BudgetAlerts`, subscribe your email, and **click the confirmation link**. Copy the Topic ARN.
3. **Lambda** — create a Python 3.12 function `expenseLogic`, paste in [`lambda/lambda_function.py`](lambda/lambda_function.py), and **Deploy**. Add an environment variable `TOPIC_ARN` (your SNS ARN), and attach `AmazonDynamoDBFullAccess` + `AmazonSNSFullAccess` to its role.
4. **API Gateway** — create an HTTP API, integrate the Lambda, add a `POST /track` route, enable CORS (`*`, `POST`, `OPTIONS`, `content-type`), and copy the Invoke URL.
5. **S3** — edit `frontend/index.html` to set `API_URL` to your Invoke URL, then upload it to a public bucket with static website hosting enabled.

> **Note:** `frontend/index.html` ships with `API_URL` set to a placeholder (`YOUR-API-URL-HERE`). Replace it with your own API Gateway URL before using.

---

## A note on security

This project intentionally uses open settings to keep the learning curve gentle: `*` CORS, a public S3 bucket, public API, and broad IAM policies. **That is fine for a personal learning build, but not for production.** Before exposing it more widely, you'd want to:

- Restrict CORS from `*` to your actual site URL
- Add API throttling and per-user data separation
- Replace `FullAccess` IAM policies with least-privilege ones
- Set an AWS **billing alarm** (a zero-spend budget) as a tripwire

---

## Cost

Runs comfortably within the AWS free tier for personal use. Pricing varies by region and changes over time, so set a billing alarm rather than relying on estimates.

---

## License

MIT — use it, learn from it, build on it.
