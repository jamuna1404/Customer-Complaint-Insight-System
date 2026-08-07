# Database Design

## Overview

ComplaintIQ uses **Supabase (PostgreSQL)** as its primary relational database management system.

The database is designed to support complaint intelligence, business analytics, AI-assisted decision support, and historical analysis. The schema follows relational database principles to maintain data consistency, minimize redundancy, and enable scalable analytical processing.

Unlike traditional complaint management systems, ComplaintIQ stores both operational complaint data and analytical snapshots through **Analysis Sessions**, allowing historical comparisons and reproducible business insights.

---

# Database Design Objectives

The database is designed to:

• Store complaint data from multiple sources.

• Maintain relationships between business units and complaints.

• Support complaint enrichment and analytical processing.

• Store historical analysis sessions.

• Preserve AI-generated insights.

• Generate downloadable reports.

• Maintain notification history.

• Enable future enterprise integrations.

---

# Database Tables

The ComplaintIQ database consists of the following tables:

1. business_units

2. complaints

3. analysis_sessions

4. analysis_complaints

5. ai_insights

6. reports

7. notifications

---

# Table 1 : business_units

## Description

Stores the business services monitored by ComplaintIQ.

Examples:

• Food Delivery

• Grocery

• Dining

• Payments

• Customer Support

### Attributes

| Column | Type | Description |
|---------|------|-------------|
| business_unit_id | UUID | Primary Key |
| name | VARCHAR | Business Unit Name |
| description | TEXT | Description |
| status | VARCHAR | Active / Inactive |
| created_at | TIMESTAMP | Creation Time |

---

Relationship

One Business Unit

↓

Many Complaints

(1 : N)

---

# Table 2 : complaints

## Description

Stores all customer complaints received by the system.

Complaints may originate from:

• CSV Import

• Manual Sample Data

• Enterprise API

Each complaint passes through the Validation Service and Enrichment Engine before analytical processing.

### Attributes

| Column | Type | Description |
|---------|------|-------------|
| complaint_id | UUID | Primary Key |
| business_unit_id | UUID | Foreign Key |
| complaint_source | VARCHAR | CSV / Manual / API |
| title | VARCHAR | Complaint Title |
| complaint_text | TEXT | Complaint Description |
| complaint_date | TIMESTAMP | Complaint Date |
| complaint_channel | VARCHAR | App / Web / Email / Call |
| city | VARCHAR | Customer City |
| state | VARCHAR | Customer State |
| status | VARCHAR | Open / In Progress / Closed |
| sentiment | VARCHAR | Existing or Generated |
| category | VARCHAR | Existing or Generated |
| priority | VARCHAR | Existing or Generated |
| keywords | TEXT | Existing or Generated |
| language | VARCHAR | Complaint Language |
| created_at | TIMESTAMP | Creation Time |

---

Relationship

One Complaint

↓

May belong to multiple Analysis Sessions

(M : N)

---

# Table 3 : analysis_sessions

## Description

This is the central table of ComplaintIQ.

Each record represents one complete analytical execution performed on a collection of complaints.

The dashboard, AI Insights, Reports, and Notifications are generated from Analysis Sessions.

### Attributes

| Column | Type | Description |
|---------|------|-------------|
| analysis_session_id | UUID | Primary Key |
| business_unit_id | UUID | Foreign Key |
| analysis_name | VARCHAR | Session Name |
| analysis_period_start | DATE | Start Date |
| analysis_period_end | DATE | End Date |
| total_complaints | INTEGER | Total Complaints |
| processed_complaints | INTEGER | Successfully Processed |
| processing_status | VARCHAR | Running / Completed / Failed |
| processing_time | FLOAT | Processing Duration |
| overall_sentiment | VARCHAR | Overall Sentiment |
| complaint_growth_rate | DECIMAL | Growth Percentage |
| top_categories | JSON | Category Summary |
| top_keywords | JSON | Keyword Summary |
| trend_summary | TEXT | Trend Overview |
| created_at | TIMESTAMP | Session Creation Time |

---

Relationship

One Analysis Session

↓

Many Complaints

(M : N)

↓

One AI Insight

↓

Many Reports

↓

Many Notifications

---

# Table 4 : analysis_complaints

## Description

This junction table maintains the relationship between Analysis Sessions and Complaints.

It records exactly which complaints were included in a particular analytical execution.

This enables historical traceability, auditing, and reproducibility.

### Attributes

| Column | Type | Description |
|---------|------|-------------|
| id | UUID | Primary Key |
| analysis_session_id | UUID | Foreign Key |
| complaint_id | UUID | Foreign Key |

---

Relationship

Many Complaints

↔

Many Analysis Sessions

(M : N)

---

# Table 5 : ai_insights

## Description

Stores AI-generated business intelligence created from completed Analysis Sessions.

The insights remain stored to preserve historical AI recommendations and avoid unnecessary regeneration.

### Attributes

| Column | Type | Description |
|---------|------|-------------|
| insight_id | UUID | Primary Key |
| analysis_session_id | UUID | Foreign Key |
| executive_summary | TEXT | Executive Summary |
| root_cause | TEXT | Root Cause Analysis |
| business_risk | TEXT | Identified Risks |
| recommendation | TEXT | Suggested Actions |
| confidence_score | DECIMAL | AI Confidence |
| model_name | VARCHAR | AI Model Used |
| generated_at | TIMESTAMP | Generation Time |

---

Relationship

One Analysis Session

↓

One AI Insight

(1 : 1)

---

# Table 6 : reports

## Description

Stores generated reports associated with Analysis Sessions.

Reports are downloadable artifacts intended for business analysts and management.

### Attributes

| Column | Type | Description |
|---------|------|-------------|
| report_id | UUID | Primary Key |
| analysis_session_id | UUID | Foreign Key |
| report_name | VARCHAR | Report Title |
| report_type | VARCHAR | PDF / DOCX / HTML |
| storage_path | TEXT | File Location |
| generated_at | TIMESTAMP | Generation Time |

---

Relationship

One Analysis Session

↓

Many Reports

(1 : N)

---

# Table 7 : notifications

## Description

Stores business alerts generated from completed Analysis Sessions.

Notifications inform analysts about significant complaint trends, business risks, and AI recommendations.

### Attributes

| Column | Type | Description |
|---------|------|-------------|
| notification_id | UUID | Primary Key |
| analysis_session_id | UUID | Foreign Key |
| notification_type | VARCHAR | Alert Type |
| title | VARCHAR | Notification Title |
| message | TEXT | Notification Content |
| priority | VARCHAR | Low / Medium / High |
| is_read | BOOLEAN | Read Status |
| created_at | TIMESTAMP | Notification Time |

---

Relationship

One Analysis Session

↓

Many Notifications

(1 : N)

---

# Entity Relationship Summary

Business Unit

↓

Complaints

↓

Analysis Sessions

↕

Analysis Complaints

↓

AI Insights

↓

Reports

↓

Notifications

---

# Naming Convention

The database follows PostgreSQL naming conventions.

## Tables

• business_units

• complaints

• analysis_sessions

• analysis_complaints

• ai_insights

• reports

• notifications

---

## Primary Keys

All tables use UUID as the primary key.

Example:

• complaint_id

• analysis_session_id

• report_id

---

## Foreign Keys

• complaints.business_unit_id

→ business_units.business_unit_id

• analysis_sessions.business_unit_id

→ business_units.business_unit_id

• analysis_complaints.analysis_session_id

→ analysis_sessions.analysis_session_id

• analysis_complaints.complaint_id

→ complaints.complaint_id

• ai_insights.analysis_session_id

→ analysis_sessions.analysis_session_id

• reports.analysis_session_id

→ analysis_sessions.analysis_session_id

• notifications.analysis_session_id

→ analysis_sessions.analysis_session_id

---

# Database Design Principles

The ComplaintIQ database follows the following principles:

• Relational Database Design

• Data Normalization

• Referential Integrity

• Historical Analysis Preservation

• AI-Assisted Decision Support

• Scalable Enterprise Architecture

• Modular Entity Design

• Snapshot-Based Analytics

The Analysis Session acts as the central analytical entity, allowing ComplaintIQ to preserve historical business intelligence while maintaining complete traceability between raw complaint data and generated insights.

---

## Status

Draft : ✅

Reviewed : ✅

Approved : ✅ (Architecture Freeze v1.0)