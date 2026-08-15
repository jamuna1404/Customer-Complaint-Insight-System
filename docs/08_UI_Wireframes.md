# 08 — UI Wireframes

## Overview

ComplaintIQ V2 is designed as an AI-powered Complaint Intelligence and Decision Support Platform for a Business Analyst.

The interface follows a single-user-role model:

**Business Analyst**

The UI is centered around a unified Dashboard that acts as the primary command center for accessing complaint data, analytical results, AI-generated intelligence, reports, and notifications.

The UI architecture follows the system pipeline:

```text
                         ┌──────────────────────┐
                         │  Business Analyst    │
                         └──────────┬───────────┘
                                    │
                           Login / Dashboard
                                    │
                                    ▼
                     ┌─────────────────────────┐
                     │      Flask Backend      │
                     └──────────┬──────────────┘
                                │
        ┌───────────────────────┼────────────────────────┐
        │                       │                        │
        ▼                       ▼                        ▼
 Data Management         Analytics Engine         AI Engine
        │                       │                        │
        ▼                       ▼                        ▼
 Complaint Database     ML/NLP Processing      AI Agents
        │                       │                        │
        └───────────────┬───────┴──────────────┬─────────┘
                        ▼                      ▼
               Dashboard & Reports      Notifications
```

The UI therefore presents these capabilities as connected parts of one decision-support workflow rather than as independent applications.

---

# 1. Login Page

## Purpose

Provides secure access to the ComplaintIQ platform.

## Main Components

* ComplaintIQ branding
* Product description
* Work Email
* Password
* Show / Hide Password
* Sign In button
* Authentication feedback
* Loading state

## User Flow

```text
Business Analyst
       ↓
     Login
       ↓
Supabase Authentication
       ↓
Successful Authentication
       ↓
    Dashboard
```

Authentication is handled through Supabase Auth and the Flask backend.

---

# 2. Main Dashboard

## Purpose

The Dashboard is the primary workspace and command center of ComplaintIQ.

It provides the Business Analyst with a consolidated view of:

* Complaint activity
* Business KPIs
* Analytical trends
* ML/NLP results
* AI-generated insights
* Important notifications
* Recent reports
* Recent analysis activity

The Dashboard should allow the analyst to understand the current business situation without manually navigating through multiple unrelated screens.

---

## Dashboard Layout

```text
┌───────────────────────────────────────────────────────────────┐
│ ComplaintIQ                    Search   🔔   Business Analyst │
├──────────────┬────────────────────────────────────────────────┤
│              │                                                │
│ Dashboard    │  Overview                                      │
│              │                                                │
│ Data         │  ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐ │
│ Management   │  │ Total  │ │ Open   │ │Negative│ │Critical│ │
│              │  │Compl.  │ │Cases   │ │Sentim. │ │Cases   │ │
│ Analytics    │  └────────┘ └────────┘ └────────┘ └────────┘ │
│              │                                                │
│ AI Insights  │  ┌────────────────────┐ ┌───────────────────┐│
│              │  │ Complaint Trends    │ │ AI Executive     ││
│ Reports      │  │                    │ │ Brief             ││
│              │  │      Chart         │ │                   ││
│ Notifications│  │                    │ │ Key business      ││
│              │  └────────────────────┘ │ insight           ││
│              │                         └───────────────────┘│
│              │                                                │
│              │  ┌────────────────────┐ ┌───────────────────┐│
│              │  │ Complaint Analysis │ │ Notifications     ││
│              │  │                    │ │                   ││
│              │  │ Categories         │ │ Important alerts  ││
│              │  │ Sentiment          │ │ and risks         ││
│              │  └────────────────────┘ └───────────────────┘│
│              │                                                │
│              │  Recent Analysis / Reports                     │
└──────────────┴────────────────────────────────────────────────┘
```

---

# 3. Data Management

## Purpose

Data Management controls how complaint data enters and is maintained within ComplaintIQ.

The primary objective is to connect ComplaintIQ with the organization's complaint data source.

The architecture supports three ingestion methods:

```text
Company Database
       │
       ▼
Data Management
       │
       ├── Existing Company Data
       │
       ├── CSV Import
       │
       └── Future API Integration
```

CSV is an optional development and demonstration method rather than the primary product workflow.

---

## Data Management Interface

The interface may provide:

* Data source information
* Complaint record count
* Latest data update
* Data validation status
* CSV Import option
* Import history
* Data processing status

---

# 4. Complaint Database / Complaint Explorer

## Purpose

Allows the Business Analyst to inspect the complaint records that form the foundation of the analytical system.

The complaint explorer is accessed through Data Management or from analytical results.

---

## Main Components

* Search
* Date range filter
* Business Unit filter
* Category filter
* Sentiment filter
* Priority filter
* Status filter
* Complaint table

---

## Complaint Record

A selected complaint may display:

* Complaint ID
* Complaint text
* Business Unit
* Category
* Sentiment
* Priority
* Keywords
* Language
* Status
* Complaint date

The complaint explorer provides traceability between business-level insights and the underlying complaint records.

---

# 5. Analytics Engine Interface

## Purpose

The Analytics section provides detailed analytical results produced by the Analytics Engine.

The Business Analyst can explore the patterns identified from the complaint database.

---

## Analytics Components

### Complaint Volume

* Total complaint count
* Complaint growth
* Daily trends
* Weekly trends
* Monthly trends

### Sentiment Analysis

* Positive
* Neutral
* Negative
* Sentiment trend

### Category Analysis

* Category distribution
* Most frequent categories
* Category trends

### Keyword Analysis

Displays frequently occurring keywords extracted from complaint text.

### Business Unit Analysis

Displays complaint metrics associated with the selected business unit.

---

# 6. ML / NLP Processing Results

## Purpose

The ML/NLP processing layer enriches complaint data and provides analytical attributes used by the Analytics Engine.

The UI may expose these results through the Analytics and Complaint Explorer interfaces.

---

## Processing Results

Possible outputs include:

* Sentiment
* Complaint Category
* Priority
* Keywords
* Language
* Complaint clusters
* Trend patterns

The Business Analyst can use these results to investigate why complaint patterns are occurring.

---

# 7. Analysis Session

## Purpose

An Analysis Session represents a specific execution of the analytical pipeline.

Each execution creates a historical analytical snapshot.

```text
Complaint Database
       ↓
ML / NLP Processing
       ↓
Analytics Engine
       ↓
Analysis Session
```

---

## Analysis Session Interface

The page displays:

* Analysis Session information
* Analysis period
* Complaint count
* Processing status
* KPI results
* Sentiment results
* Category results
* Keyword results
* Trend results
* AI-generated intelligence

The Business Analyst can open a previous Analysis Session to review historical results.

---

# 8. AI Engine / AI Insights

## Purpose

The AI Engine transforms analytical results into business intelligence and decision support.

The AI layer works on completed Analysis Sessions rather than directly processing the entire raw complaint database.

---

## AI Interface

The AI Insights section displays:

### Executive Summary

A concise interpretation of the current business situation.

### Key Insights

Important patterns identified from the analytical results.

### Root Cause Analysis

Potential causes behind significant complaint trends.

### Business Recommendations

Suggested actions based on the identified problems.

### Risk Assessment

Displays:

* Risk level
* Affected area
* Risk description
* Priority

### Suggested Actions

Practical actions that the Business Analyst can consider.

---

# 9. AI Agent Representation

The current UI treats the AI Engine as one integrated capability.

The logical AI components are:

```text
AI Engine
    │
    ├── Insight Agent
    │
    ├── Recommendation Agent
    │
    └── Risk Assessment Agent
```

In the current implementation, these may be implemented as separate functions or services using a common AI model.

The UI does not expose the technical agent architecture to the user.

The Business Analyst simply interacts with the resulting business intelligence.

---

# 10. Reports

## Purpose

Reports provide a persistent and downloadable representation of analytical and AI-generated findings.

Reports are generated from Analysis Sessions and AI Insights.

---

## Reports Interface

The Reports section displays:

* Report name
* Analysis Session
* Report type
* Generated date
* Status
* Download option

---

## Report Types

Possible reports include:

* Executive Report
* Complaint Analysis Report
* Weekly Report
* Monthly Report

---

# 11. Notifications

## Purpose

Notifications communicate important business events that require the Business Analyst's attention.

Notifications are generated from analytical findings and risk assessments.

---

## Notification Examples

* Complaint volume spike
* Negative sentiment increase
* High-risk category detected
* Significant trend detected
* Critical business issue
* Important AI recommendation

---

## Notification Interface

Each notification contains:

* Title
* Description
* Priority
* Date
* Read / Unread status

Notifications are accessible from the main Dashboard and through the dedicated Notifications section.

---

# 12. Business Analyst Profile

## Purpose

Provides basic information about the authenticated user.

## Current Version

The profile area displays:

* User Email
* Role
* Authentication Provider
* Logout

The current version supports only one application role:

**Business Analyst**

Multiple roles and permission systems are outside the current scope.

---

# 13. Primary User Journey

The primary ComplaintIQ workflow is:

```text
Business Analyst
       ↓
     Login
       ↓
   Dashboard
       ↓
Understand Business Situation
       ↓
 ┌─────┼──────────┐
 ▼     ▼          ▼
Data  Analytics   AI
Mgmt. Engine     Engine
 │      │          │
 ▼      ▼          ▼
DB     ML/NLP     Insights
 │      │          │
 └──────┼──────────┘
        ▼
Dashboard / Reports
        │
        ▼
Notifications
        │
        ▼
Business Decision
```

---

# 14. Investigation Flow

When the Business Analyst notices an unusual trend:

```text
Dashboard
    ↓
Identify Issue
    ↓
Open Analytics
    ↓
Analyze Trend / Category / Sentiment
    ↓
Open Analysis Session
    ↓
Review AI Insights
    ↓
Review Recommendations
    ↓
Inspect Related Complaints
    ↓
Generate Report
```

This flow connects high-level business intelligence with the underlying complaint records.

---

# 15. CSV Investigation Flow

CSV remains available as an optional data source.

```text
Data Management
       ↓
CSV Import
       ↓
Validation
       ↓
Enrichment
       ↓
Complaint Database
       ↓
Analytics
       ↓
Analysis Session
       ↓
AI Insights
```

CSV does not replace the organization's primary complaint database.

---

# 16. UI Design Principles

The ComplaintIQ interface follows these principles:

* Professional enterprise SaaS appearance
* Clear information hierarchy
* Dashboard-first workflow
* Minimal unnecessary interaction
* Data-driven visualization
* AI-assisted decision support
* Clear connection between insights and source complaints
* Historical analysis visibility
* Consistent navigation
* Responsive design
* Clear status and error feedback

The UI should prioritize **business understanding and decision-making** rather than simply displaying large numbers of charts.

---

# 17. Navigation Structure

The main navigation is organized around the ComplaintIQ workflow:

```text
ComplaintIQ
│
├── Dashboard
│
├── Data Management
│   ├── Complaint Explorer
│   └── CSV Import
│
├── Analytics
│   └── Analysis Sessions
│
├── AI Insights
│
├── Reports
│
├── Notifications
│
└── Profile
```

This navigation reflects the system architecture while keeping the Dashboard as the central workspace.

---

# Current UI Scope

The current version includes:

* Single Login
* Single Business Analyst Role
* Single Dashboard
* Data Management
* Complaint Explorer
* Analytics
* Analysis Sessions
* AI Insights
* Reports
* Notifications
* Optional CSV Import
* Profile / Logout

The current version does not include:

* Multiple user roles
* Multiple dashboards
* Customer-facing interface
* Public registration
* Mobile application
* Advanced conversational AI interface
* Full autonomous multi-agent orchestration

---

## Status

Draft : ✅

Reviewed : ⏳

Approved : ⏳
