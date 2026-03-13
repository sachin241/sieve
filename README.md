# sieve

OpportunityHub
A smart system that helps students track internship and opportunity notifications from scattered sources like emails and messages, organize them automatically, and highlight important deadlines.

Problem
Students receive internship opportunities from many places:

WhatsApp groups

Emails

Telegram channels

College forums

These messages quickly get buried in long conversations, making it difficult to find:

Application links

Eligibility criteria

Deadlines

As a result, students often miss valuable opportunities.

Solution
Opportunity Compass collects opportunity notifications and converts them into a structured, searchable dashboard.

The system extracts key information from messages and highlights urgent deadlines so students can easily track applications.

Features
Opportunity Collection
Collects opportunity notifications from messages or emails and sends them to the platform.

Automatic Data Extraction
Extracts important details such as:

Company name

Role / position

Eligibility

Application deadline

Application link

Preference‑Based Filtering
Users can filter opportunities based on their:

Skills

Interests

Preferred roles

Deadline Severity Indicator
Color indicators help students quickly identify urgency:

🟢 Green – Plenty of time
🟡 Yellow – Deadline approaching
🔴 Red – Urgent deadline

Centralized Dashboard
All opportunities appear in a single organized interface where students can search and track them easily.

How It Works
Opportunity messages are collected from notifications or emails.

The system analyzes the message text.

Important details are extracted.

Opportunities are stored in a database.

Users view them in a filtered dashboard with deadline indicators.

Tech Stack
Frontend

React / Next.js

Backend

Node.js / Python

Database

Firebase / Supabase

Processing

NLP / pattern‑based text extraction

Hosting

Vercel / Firebase Hosting

Project Structure
project-root
│
├── frontend
│   ├── dashboard UI
│   └── opportunity filters
│
├── backend
│   ├── message parser
│   ├── extraction logic
│   └── API
│
└── database
    └── opportunity storage
Future Improvements
AI‑based opportunity classification

Personalized recommendations

Email and notification integrations

Deadline reminders and alerts

Mobile application

Impact
This system helps students:

Save time searching through messages

Organize scattered opportunity information

Track deadlines effectively

Discover relevant internships faster
