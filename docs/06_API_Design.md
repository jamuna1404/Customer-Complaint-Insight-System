# API Design

## Overview

ComplaintIQ follows a RESTful API architecture where the Flask backend exposes endpoints for complaint management, analytical processing, AI-generated insights, reports, and dashboard visualization.

Each endpoint performs a single responsibility and communicates with the Supabase database through backend services.

The API layer acts as the communication bridge between the frontend dashboard and the backend modules.

---

# API Architecture

Frontend Dashboard

↓

REST API

↓

Flask Backend

↓

Business Services

↓

Supabase Database

---

# API Modules

The ComplaintIQ API is divided into the following modules:

• Business Units

• Complaints

• Analysis Sessions

• AI Insights

• Reports

• Notifications

---

# 1. Business Unit APIs

## Get All Business Units

GET

/api/business-units

Purpose

Returns all business units available in the organization.

---

## Get Single Business Unit

GET

/api/business-units/{id}

Purpose

Returns details of a selected business unit.

---

# 2. Complaint APIs

## Import Complaints

POST

/api/complaints/import

Purpose

Imports complaint data from a CSV file.

Workflow

CSV Upload

↓

Validation

↓

Enrichment

↓

Database Storage

↓

Response

---

## Create Complaint

POST

/api/complaints

Purpose

Adds a manually entered complaint.

---

## Get All Complaints

GET

/api/complaints

Purpose

Returns complaints with filtering and pagination.

Supported Filters

• Business Unit

• Status

• Category

• Priority

• Date Range

---

## Get Complaint Details

GET

/api/complaints/{id}

Purpose

Returns complete information about one complaint.

---

## Update Complaint Status

PUT

/api/complaints/{id}

Purpose

Updates complaint status.

Example

Open

↓

In Progress

↓

Closed

---

# 3. Analysis Session APIs

## Generate Analysis

POST

/api/analysis/run

Purpose

Creates a new Analysis Session from selected complaints.

Workflow

Selected Complaints

↓

Analytics Engine

↓

Analysis Session

↓

AI Processing

↓

Database

---

## Get All Analysis Sessions

GET

/api/analysis

Purpose

Returns all completed Analysis Sessions.

---

## Get Analysis Session

GET

/api/analysis/{id}

Purpose

Returns detailed analytical information.

---

## Get Complaints in Analysis

GET

/api/analysis/{id}/complaints

Purpose

Returns all complaints associated with the selected Analysis Session.

---

# 4. AI Insight APIs

## Generate AI Insights

POST

/api/insights/generate/{analysis_id}

Purpose

Generates AI insights for an Analysis Session.

---

## Get AI Insight

GET

/api/insights/{analysis_id}

Purpose

Returns stored AI insights.

---

# 5. Report APIs

## Generate Report

POST

/api/reports/generate/{analysis_id}

Purpose

Generates a downloadable business report.

---

## Get Reports

GET

/api/reports

Purpose

Returns generated reports.

---

## Download Report

GET

/api/reports/{report_id}/download

Purpose

Downloads the selected report.

---

# 6. Notification APIs

## Get Notifications

GET

/api/notifications

Purpose

Returns all notifications.

---

## Mark Notification as Read

PUT

/api/notifications/{id}

Purpose

Updates notification status.

---

## Delete Notification

DELETE

/api/notifications/{id}

Purpose

Removes a notification.

---

# Dashboard APIs

## Dashboard Overview

GET

/api/dashboard

Purpose

Returns all dashboard KPIs.

Response includes

• Total Complaints

• Open Complaints

• Overall Sentiment

• Top Categories

• Recent Analysis

• Latest AI Insights

---

## Dashboard Charts

GET

/api/dashboard/charts

Purpose

Returns chart-ready analytical data.

Charts include

• Complaint Trend

• Sentiment Distribution

• Category Distribution

• Business Unit Comparison

---

# Future APIs

Future versions may include:

POST /api/chat

AI Business Assistant

---

POST /api/predict

Predict future complaint trends

---

POST /api/forecast

Business forecasting

---

POST /api/integrations

Connect external enterprise systems

---

# API Design Principles

The ComplaintIQ API follows the following principles:

• RESTful Architecture

• Resource-Based Endpoints

• Modular API Design

• Stateless Communication

• JSON Data Exchange

• Secure Authentication

• Scalable Service Integration

Each API endpoint performs one dedicated responsibility while interacting with the backend services to retrieve, process, and store business information.

---

## Status

Draft : ✅

Reviewed : ✅

Approved : ✅