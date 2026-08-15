# 09 — Antigravity Prompts

## Overview

Antigravity is used as an AI-assisted development tool for implementing ComplaintIQ V2.

The project architecture, database design, backend workflow, AI workflow, API design, and UI wireframes are defined by the project documentation.

Antigravity must implement the documented architecture rather than independently redesigning the system.

The following rules apply to all Antigravity development tasks.

---

# 1. Source of Truth

Before implementing any feature, Antigravity must inspect the relevant documentation in the `docs/` directory.

The following documents are the primary technical references:

```text
00_Business_Questions.md
00.5_Domain_Model.md
01_Product_Vision.md
02_System_Architecture.md
03_Database_Design.md
04_Backend_Workflow.md
05_AI_Workflow.md
06_API_Design.md
07_Folder_Structure.md
08_UI_Wireframes.md
```

The documentation defines the intended architecture and functional behavior.

Antigravity must not replace the documented architecture with a different architecture unless explicitly instructed.

---

# 2. Architecture Rules

ComplaintIQ V2 uses:

* Flask
* Supabase
* PostgreSQL
* HTML
* CSS
* JavaScript
* Python-based ML/NLP processing
* AI-assisted decision support

The primary architecture is:

```text
Business Analyst
       ↓
Login / Dashboard
       ↓
Flask Backend
       ↓
┌──────────────┬────────────────┬──────────────┐
│              │                │              │
▼              ▼                ▼              ▼
Data        Analytics          AI          Notifications
Management  Engine             Engine
│              │                │
▼              ▼                ▼
Complaint    ML/NLP          AI Logic
Database     Processing
       │          │              │
       └──────────┴──────────────┘
                  ↓
          Dashboard & Reports
```

---

# 3. Development Approach

Antigravity must implement ComplaintIQ incrementally.

Do not generate the entire application in one operation.

The recommended development cycle is:

```text
Understand Requirement
        ↓
Inspect Existing Code
        ↓
Implement One Module
        ↓
Run Application
        ↓
Test Module
        ↓
Fix Issues
        ↓
Review Implementation
        ↓
Commit Changes
        ↓
Move to Next Module
```

Each module must be verified before development continues.

---

# 4. Existing V1 Preservation

The original Streamlit version of ComplaintIQ must remain preserved.

The V1 implementation is represented by:

```text
app_v1_streamlit.py
```

The original Streamlit `pages/` directory should not be modified unless explicitly required.

The Flask V2 application must not depend on the V1 Streamlit implementation.

---

# 5. Authentication Prompt

Authentication is implemented using:

* Flask
* Supabase Authentication
* Flask session
* Environment variables

The current application supports:

```text
Single User Role
      ↓
Business Analyst
```

Authentication requirements:

* Login
* Logout
* Protected Dashboard
* Invalid credential handling
* Session validation
* Authentication error handling

Sensitive credentials must never be hardcoded.

Required environment variables:

```text
SUPABASE_URL
SUPABASE_ANON_KEY
FLASK_SECRET_KEY
```

The `.env` file must never be committed to Git.

---

# 6. Data Management Prompt

Data Management must support three ingestion approaches:

```text
Existing Company Data
        │
        ├── CSV Import
        │
        └── Future API Integration
```

CSV is primarily intended for development, testing, and demonstration.

The system should be designed so that future API ingestion can replace or supplement CSV ingestion without changing the analytical architecture.

Data Management must perform:

```text
Import
  ↓
Validation
  ↓
Enrichment
  ↓
Storage
```

---

# 7. Complaint Processing Prompt

Complaint records must be validated before entering the analytical pipeline.

Validation should handle:

* Required fields
* Invalid values
* Invalid dates
* Empty complaint text
* Duplicate records
* Invalid Business Units

After validation, the Enrichment Engine may generate missing:

* Sentiment
* Category
* Priority
* Keywords
* Language

Existing valid analytical attributes should not be unnecessarily overwritten.

---

# 8. Analytics Prompt

The Analytics Engine operates on complaint collections rather than individual complaint records.

It should calculate:

* Total Complaints
* Complaint Growth
* Sentiment Distribution
* Category Distribution
* Top Keywords
* Complaint Trends
* Resolution Statistics
* Business KPIs

Analytics results must be associated with an Analysis Session.

---

# 9. Analysis Session Prompt

Each execution of the analytical pipeline creates a new Analysis Session.

Analysis Sessions represent historical analytical snapshots.

Do not overwrite previous Analysis Sessions.

The system must maintain traceability between:

```text
Analysis Session
       ↓
analysis_complaints
       ↓
Complaints
```

This allows the Business Analyst to identify which complaints contributed to a particular analytical result.

---

# 10. AI Engine Prompt

The AI Engine processes completed Analysis Sessions.

It should not unnecessarily process the entire raw complaint database.

The logical AI components are:

```text
AI Engine
   │
   ├── Insight Agent
   ├── Recommendation Agent
   └── Risk Assessment Agent
```

For the current version, these components may be implemented as Python functions, services, or prompts using a common AI model.

A true multi-agent orchestration framework is not required for the current version.

The AI Engine should generate:

* Executive Summary
* Key Insights
* Root Cause Analysis
* Business Recommendations
* Risk Assessment
* Suggested Actions

AI outputs must be stored and associated with the corresponding Analysis Session.

---

# 11. Reports Prompt

Reports must be generated from:

```text
Analysis Session
       +
AI Insights
```

Possible report types include:

* Executive Report
* Complaint Analysis Report
* Weekly Report
* Monthly Report

Reports should be stored using appropriate Supabase storage/database mechanisms.

---

# 12. Notifications Prompt

Notifications should be generated when meaningful business conditions are detected.

Examples include:

* Complaint spikes
* Negative sentiment increases
* High-risk categories
* Significant trends
* Important recommendations

Notifications must be associated with the relevant Analysis Session.

---

# 13. Dashboard Prompt

The Dashboard is the primary command center.

It should display:

* Complaint KPIs
* Complaint trends
* Sentiment information
* Category information
* AI Executive Brief
* Important notifications
* Recent Analysis Sessions
* Recent reports

The Dashboard should retrieve processed information from the backend rather than performing complex analytical calculations in the frontend.

---

# 14. UI Implementation Prompt

The UI must follow `08_UI_Wireframes.md`.

The visual direction should be:

* Professional enterprise SaaS
* Modern
* Clean
* Data-focused
* Responsive
* Clear information hierarchy
* Consistent navigation
* Strong AI insight presentation

The Dashboard should remain the central workspace.

Do not create unnecessary pages or navigation items that are not supported by the architecture.

---

# 15. Database Prompt

Supabase PostgreSQL is the primary database.

The documented database design must be followed.

Core tables:

```text
business_units
complaints
analysis_sessions
analysis_complaints
ai_insights
reports
notifications
```

The relationships defined in `03_Database_Design.md` must be preserved.

Do not create unnecessary tables simply to solve a local implementation problem.

If a database change becomes necessary, stop and explain the reason before making the architectural change.

---

# 16. API Prompt

Flask APIs must follow the endpoint structure defined in:

```text
06_API_Design.md
```

API responsibilities should remain separated from business logic.

The preferred flow is:

```text
API Route
    ↓
Service
    ↓
Repository
    ↓
Supabase
```

Business logic should not be unnecessarily placed directly inside route handlers.

---

# 17. Security Rules

Antigravity must:

* Never hardcode credentials.
* Never expose secret keys in frontend code.
* Never commit `.env`.
* Validate user input.
* Protect authenticated routes.
* Handle authentication errors safely.
* Avoid logging passwords or authentication tokens.
* Avoid exposing sensitive database information in API responses.

---

# 18. Code Quality Rules

Generated code should:

* Follow clear naming conventions.
* Use modular functions.
* Avoid unnecessary duplication.
* Include useful comments for non-obvious logic.
* Keep business logic separate from presentation.
* Handle errors explicitly.
* Avoid unnecessary dependencies.

Code should remain understandable to a developer who did not generate it.

---

# 19. Testing Rules

Each module must be tested after implementation.

Testing should include:

### Functional Testing

Verify that the feature performs its intended operation.

### Error Testing

Verify behavior when invalid data or unexpected conditions occur.

### Integration Testing

Verify communication between:

* Flask
* Supabase
* Services
* Frontend

### Regression Testing

Verify that previously completed modules continue working after new changes.

---

# 20. Permission Rules

Antigravity may inspect project files and perform safe local development operations.

Before performing potentially destructive or externally impactful operations, request confirmation.

Examples include:

* Deleting files
* Dropping database tables
* Running destructive SQL
* Force-pushing Git branches
* Overwriting important project files
* Exposing credentials
* Making external authentication changes

Do not execute commands that expose environment secrets.

---

# 21. Module Completion Rule

A module is considered complete only when:

```text
Implementation
     ↓
Application Runs
     ↓
Feature Tested
     ↓
Errors Resolved
     ↓
Existing Features Verified
     ↓
Git Checkpoint Created
```

Only then should the next module begin.

---

# 22. Development Order

The recommended implementation sequence is:

```text
1. Authentication
        ↓
2. Supabase Database
        ↓
3. Data Management
        ↓
4. Complaint Processing
        ↓
5. Analytics Engine
        ↓
6. Analysis Sessions
        ↓
7. AI Engine
        ↓
8. Dashboard Integration
        ↓
9. Reports
        ↓
10. Notifications
        ↓
11. UI Refinement
        ↓
12. Testing
```

The sequence may be adjusted when necessary, but major architectural changes must not be introduced without review.

---

# 23. Master Antigravity Instruction

The following instruction should be included when starting a new major development task:

```text
You are implementing ComplaintIQ V2.

Before making changes:

1. Inspect the existing project.
2. Read the relevant files inside docs/.
3. Understand the current implementation.
4. Preserve previously completed functionality.
5. Implement only the requested module.
6. Do not redesign the architecture.
7. Do not create unnecessary files, tables, APIs, or dependencies.
8. Keep sensitive credentials secure.
9. Explain the files changed and why.
10. Run appropriate tests after implementation.
11. Stop after the requested module is complete.

The project documentation is the source of truth.
If the requested implementation conflicts with the documented architecture, stop and explain the conflict instead of silently redesigning the system.
```

---

# 24. Final Development Principle

Antigravity is an implementation assistant, not the system architect.

The architecture and product decisions remain controlled by the project design.

The development philosophy is:

```text
We Decide
    ↓
Document
    ↓
Antigravity Implements
    ↓
We Review
    ↓
We Test
    ↓
We Commit
```

This approach allows AI-assisted development while maintaining control over the architecture, security, database design, business logic, and product direction.

---

## Status

Draft : ✅

Reviewed : ⏳

Approved : ⏳
