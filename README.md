# GreenStep: ESG Intelligence Platform

## 1. The Core Project Idea

**GreenStep: ESG Intelligence Platform** is an internal corporate sustainability tracking tool designed to monitor, analyze, and reduce an organization's carbon footprint.

Unlike standard carbon calculators, GreenStep operates on a dual-node system:

1. **Micro-Level (Employee Nodes):** Developers log daily operational metrics (commute, vCPU hours, office energy).
2. **Macro-Level (Manager Nodes):** Administrators upload corporate utility and cloud infrastructure bills.
3. **The Intelligence Layer:** The platform uses Gemini AI to perform OCR on uploaded bills, extract usage data, and generate context-aware, strategic ESG (Environmental, Social, and Governance) reduction tips.

---

## 2. The Tech Stack

This stack is optimized for rapid full-stack development and seamless AI integration.

| Layer | Technology | Purpose |
| --- | --- | --- |
| **Backend Framework** | Django (Python) | Handles routing, ORM, role-based access control, and robust MVT architecture. |
| **Frontend UI** | HTML5 + Tailwind CSS | Rapid, responsive styling. |
| **Data Visualization** | Chart.js | Renders dynamic line charts (trends) and doughnut charts (impact vs. budget). |
| **Artificial Intelligence** | Google GenAI SDK | Extracts consumption values from bill images and generates actionable reduction strategies. |
| **Document Generation** | ReportLab | Compiles real-time ESG metrics into downloadable PDF audit reports. |
| **Database (MVP)** | SQLite3 | Default Django database, perfect for local prototyping and rapid schema iterations. |

---

## 3. Required Core Functions (The MVP Scope)

To be considered a functional prototype, GreenStep must cleanly separate user experiences based on their organizational role.

**System & Authentication**

* **Secure Authentication:** Users can register, log in, and log out.
* **Role-Based Access Control (RBAC):** Django’s `is_staff` flag strictly divides the UI between Managers and Developers.
* **Profile Management:** Every user is linked to a specific department (e.g., Engineering, Operations) with a target carbon budget.

**Developer Node (Employee Interface)**

* **Personal Dashboard:** Displays the user's total carbon impact and personalized efficiency tips.
* **Activity Logger:** A form to input daily metrics (commute distance, hours worked, cloud instances running).
* **Automated Calculation:** The backend multiplies the user's input by predefined emission factors (stored in the `Category` model) to calculate CO2 impact.
* **Activity History:** A data table showing past logs with the ability to delete erroneous entries.

**Manager Node (Admin Interface)**

* **Organization Oversight:** A dashboard aggregating the total carbon footprint of all developers plus corporate overhead.
* **AI Bill Audit:** An upload interface for electricity and cloud bills. The backend sends the image to Gemini, retrieves the numerical unit consumption, and saves it.
* **Manual Override:** A fallback input field to bypass the AI if the API quota is reached or the image is unreadable.
* **Global Trends:** A visualization page showing historical emission trajectories to measure against the company's ESG targets.

---

## 4. Path to a "Production-Ready" MVP

To make this prototype production-ready (deployable to the web), we need to implement the following structural changes.

#### Phase 1: Security & Environment

* **Environment Variables (`.env`):** Remove API keys from the hardcoded `settings.py` and `views.py` files. Use the `python-dotenv` package to load these securely.
* **Debug Mode:** Set `DEBUG = False` in `settings.py`.

#### Phase 2: Database & Static Files

* **Production Database:** Migrate from SQLite to a robust relational database like PostgreSQL.
* **Static Asset Management:** Configure `WhiteNoise` for static files and set up cloud storage (like AWS S3 or Cloudinary) for `bill_image` uploads.

#### Phase 3: AI Fallback & Error Handling

* **Rate Limit Protection:** Ensure the UI gracefully notifies the user that the AI is busy and highlights the "Manual Entry" fallback without crashing the server.

#### Phase 4: Server Deployment

* **WSGI Server:** Replace the Django development server with a production-grade server like Gunicorn.
