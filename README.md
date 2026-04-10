\# ZEEUS Sustainability Evaluator



Transforming Excel-based sustainability scoring into a web application.



\## Quick Start (Docker)



```bash

docker-compose up --build

## Architecture

USER → Streamlit Frontend → Python Engine (Stage I & II Calculations) 
                                ↓
                    Session State (Temp Storage)
                                ↓
                    CSV / PDF Export Modules

**Tech Stack:** Python 3.11, Streamlit, Pandas, FPDF2, Docker

