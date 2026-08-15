# 07 — Folder Structure

## Overview

The ComplaintIQ V2 project follows a modular Flask-based folder structure designed to separate application logic, API endpoints, services, database operations, AI processing, frontend templates, and static resources.

The structure supports the current authentication module and provides a clear foundation for implementing the complaint intelligence, analytics, AI insight, reporting, and notification modules.

---

# Project Structure

```text
Customer-Complaint-Insight-System/
│
├── app.py
├── app_v1_streamlit.py
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
│
├── docs/
│   ├── 00_Business_Questions.md
│   ├── 00.5_Domain_Model.md
│   ├── 01_Product_Vision.md
│   ├── 02_System_Architecture.md
│   ├── 03_Database_Design.md
│   ├── 04_Backend_Workflow.md
│   ├── 05_AI_Workflow.md
│   ├── 06_API_Design.md
│   └── 07_Folder_Structure.md
│
├── templates/
│   ├── login.html
│   └── dashboard.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   │
│   └── js/
│       └── login.js
│
├── routes/
│   ├── auth_routes.py
│   ├── complaint_routes.py
│   ├── analysis_routes.py
│   ├── insight_routes.py
│   ├── report_routes.py
│   ├── notification_routes.py
│   └── dashboard_routes.py
│
├── services/
│   ├── import_service.py
│   ├── validation_service.py
│   ├── enrichment_service.py
│   ├── analytics_service.py
│   ├── analysis_service.py
│   ├── insight_service.py
│   ├── report_service.py
│   └── notification_service.py
│
├── database/
│   ├── supabase_client.py
│   └── repositories/
│       ├── business_unit_repository.py
│       ├── complaint_repository.py
│       ├── analysis_repository.py
│       ├── insight_repository.py
│       ├── report_repository.py
│       └── notification_repository.py
│
├── ai/
│   ├── insight_agent.py
│   ├── recommendation_agent.py
│   └── risk_agent.py
│
├── utils/
│   ├── validators.py
│   ├── decorators.py
│   └── helpers.py
│
└── tests/
    ├── test_auth.py
    ├── test_complaints.py
    ├── test_analysis.py
    └── test_dashboard.py
```

---

# 1. Application Entry Point

## app.py

The main Flask application entry point.

Responsibilities include:

* Initializing the Flask application.
* Loading environment variables.
* Initializing Supabase connectivity.
* Registering application routes.
* Starting the development server.

---

# 2. Legacy Version

## app_v1_streamlit.py

Contains the previous Streamlit implementation of ComplaintIQ.

The file is retained to preserve the original project version while V2 is developed using Flask.

The legacy implementation is not used by the Flask application.

---

# 3. Documentation

## docs/

Contains the design and planning documents used as the technical reference for ComplaintIQ V2.

The documentation defines:

* Business requirements
* Product vision
* Domain model
* System architecture
* Database design
* Backend workflow
* AI workflow
* API design
* Project structure

These documents act as the design reference during development.

---

# 4. Templates

## templates/

Contains the HTML templates rendered by Flask.

### login.html

Provides the ComplaintIQ authentication interface.

### dashboard.html

Provides the authenticated dashboard interface.

Additional pages will be added as the application modules are implemented.

---

# 5. Static Resources

## static/

Contains frontend resources used by the Flask application.

### static/css/

Contains application stylesheets.

### static/js/

Contains client-side JavaScript.

The current authentication module uses:

```text
static/css/style.css
static/js/login.js
```

---

# 6. Routes

## routes/

Contains Flask route definitions.

Each route module is responsible for a specific functional area of the application.

### auth_routes.py

Handles:

* Login
* Logout
* Authentication
* Session protection

### complaint_routes.py

Handles:

* Complaint retrieval
* Complaint creation
* Complaint updates
* Complaint filtering

### analysis_routes.py

Handles:

* Analysis creation
* Analysis execution
* Analysis history

### insight_routes.py

Handles:

* AI insight retrieval
* AI insight generation

### report_routes.py

Handles:

* Report generation
* Report retrieval
* Report download

### notification_routes.py

Handles:

* Notification retrieval
* Notification status updates

### dashboard_routes.py

Handles:

* Dashboard data
* KPI retrieval
* Chart data

---

# 7. Services

## services/

Contains the main business logic of ComplaintIQ.

The service layer separates business operations from Flask route handling.

### import_service.py

Processes complaint data received from CSV, manual input, or future APIs.

### validation_service.py

Validates complaint data before storage.

### enrichment_service.py

Generates missing analytical attributes such as:

* Sentiment
* Category
* Priority
* Keywords
* Language

### analytics_service.py

Calculates business metrics and analytical results.

### analysis_service.py

Creates and manages Analysis Sessions.

### insight_service.py

Coordinates AI-generated business insights.

### report_service.py

Generates business reports.

### notification_service.py

Generates and manages business notifications.

---

# 8. Database

## database/

Contains database connectivity and persistence-related components.

### supabase_client.py

Initializes and manages the Supabase client used by the Flask backend.

### repositories/

Contains database access logic for individual business entities.

Repositories separate database operations from the application's business logic.

---

# 9. AI

## ai/

Contains the logical AI components defined by the ComplaintIQ AI architecture.

The initial implementation may use a common AI service with separate functions or prompts.

The folder structure allows these components to evolve into independent AI agents in future versions.

### insight_agent.py

Generates executive-level insights.

### recommendation_agent.py

Generates business recommendations.

### risk_agent.py

Identifies potential business risks.

---

# 10. Utilities

## utils/

Contains reusable helper components.

### validators.py

Contains reusable validation functions.

### decorators.py

Contains reusable Flask decorators such as authentication protection.

### helpers.py

Contains common helper functions used across modules.

---

# 11. Tests

## tests/

Contains automated tests for the application.

Tests will be added as each module is implemented.

Examples include:

* Authentication testing
* Complaint processing testing
* Analysis testing
* Dashboard testing

---

# Environment Configuration

The following files are used for configuration:

```text
.env
.env.example
```

## .env

Contains local environment variables and sensitive credentials.

This file must never be committed to Git.

## .env.example

Contains placeholder environment variables that document the configuration required by the application.

This file can be committed to Git.

---

# Git Ignore

The `.gitignore` file prevents sensitive and unnecessary files from being committed.

Important ignored resources include:

```text
.env
venv/
.venv/
__pycache__/
.vscode/
```

---

# Development Principle

The project follows a modular structure in which:

```text
Routes
   ↓
Services
   ↓
Repositories
   ↓
Supabase
```

AI processing is separated into:

```text
Analysis Session
       ↓
AI Services / Agents
       ↓
AI Insights
```

This separation keeps routing, business logic, database operations, and AI processing independent from one another.

---

## Current Implementation Status

The following components are currently implemented:

```text
Flask Application          ✅
Supabase Authentication    ✅
Login Page                 ✅
Protected Dashboard        ✅
Logout                     ✅
Environment Configuration  ✅
Git Protection             ✅
```

The remaining folders and modules will be implemented progressively as development continues.

---

## Status

Draft : ✅

Reviewed : ⏳

Approved : ⏳
