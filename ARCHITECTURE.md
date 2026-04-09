\# ZEEUS Sustainability Evaluator - System Architecture



\## High-Level Architecture



USER (Browser)

&#x20;    ↓

Streamlit Frontend (Port 8501)

&#x20;    ↓

Python Calculation Engine

├─ Stage I: Economic (SUM)

├─ Stage I: Environmental ((M+S+I)×L/3)

├─ Stage II: Risk (Impact × Probability 3×3)

└─ Stage II: Opportunity (Likelihood × Impact 3×3)

&#x20;    ↓

Session State (Storage)

&#x20;    ↓

Export Modules (CSV + PDF)



\## Technology Stack



\- Frontend: Streamlit 1.56.0

\- Backend: Python 3.11

\- Math Engine: Native Python (Excel formulas)

\- Data: Pandas 3.0.2

\- PDF: fpdf2 2.8.3

\- Container: Docker + Docker Compose



\## Data Flow



1\. User inputs startup data via sidebar

2\. Stage I Calculations: Economic (SUM), Environmental/Social/Governance ((M+S+I)×L/3)

3\. Materiality Check: Score ≥ 2.0 flagged

4\. Stage II Calculations: Risk/Opportunity (Impact×Probability on 3×3 matrix)

5\. Results stored in session state

6\. Dashboard displays metrics + charts

7\. User exports CSV (raw data) or PDF (report)

