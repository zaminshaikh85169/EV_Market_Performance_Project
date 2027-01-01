# Electric Vehicle Market Performance & Insights

A runnable starter project for analysing India's EV registrations, manufacturer sales and public charging infrastructure.

## Important data note
This project uses five public CSV files mirrored in the public GitHub repository listed below. The repository README attributes the underlying dataset to Kaggle's **Detailed India EV Market Data 2001 to 2024**. The category-registration file runs from January 2001 to August 2024; manufacturer sales are annual 2015-2024. Charging-station and maker-location snapshots are not necessarily from the same date as the sales data. Always display the data period and snapshot limitation in your submission. Do not describe the dataset as live or 2026 data.

Sources:
- Dataset project / data dictionary context: https://github.com/RutujaSPawar04/India-EV-Market-Intelligence-PowerBI
- Original dataset attribution: https://www.kaggle.com/datasets/srinrealyf/india-ev-market-data

## 1. Setup (Windows)
1. Install Python 3.10+ and Tableau Public/Desktop.
2. Extract this ZIP.
3. Open Command Prompt in this folder.
4. Create an environment: `py -m venv .venv`
5. Activate it: `.venv\Scripts\activate`
6. Install packages: `pip install -r requirements.txt`
7. Download source CSVs and build the database: `python ingest.py`
8. Start the web application: `python app.py`
9. Open `http://127.0.0.1:5000`.

The first run of `ingest.py` needs an internet connection. It downloads the source CSVs into `data/raw/`, transforms the data, creates `ev_market.db`, and writes Tableau-ready CSV extracts into `data/processed/`.

## 2. Project structure
- `ingest.py`: collection, cleaning, reshaping, database load and export.
- `sql/schema.sql`: relational schema and indexes.
- `sql/analysis_queries.sql`: SQL analysis examples.
- `app.py`: Flask application and database-backed JSON endpoints.
- `templates/index.html`: responsive dashboard interface.
- `tableau/TABLEAU_BUILD_GUIDE.md`: Tableau worksheets, dashboard, story and calculated fields.
- `docs/PROJECT_DOCUMENTATION.md`: step-by-step project report.
- `docs/DEMO_VIDEO_SCRIPT.md`: end-to-end demonstration script.
- `docs/TESTING_CHECKLIST.md`: performance and acceptance checks.

## 3. Tableau connection
After running `ingest.py`, connect Tableau to `data/processed/ev_market_tableau.csv` and `data/processed/state_infrastructure.csv`. Follow `tableau/TABLEAU_BUILD_GUIDE.md` to create the workbook. Save it as `tableau/EV_Market_Insights.twbx`.

To embed a Tableau Public workbook in Flask, publish the completed workbook to Tableau Public, copy its embed URL, then set `TABLEAU_EMBED_URL` in your environment. The Flask page has an optional embed section. Do not paste a private workbook URL into a public submission.

## 4. What is and is not finished automatically
The ZIP provides the source code, data pipeline, SQL schema/queries, responsive Flask dashboard, Tableau-ready extracts, report draft, story plan and video script. You still need to run ingestion, build and publish the Tableau workbook, record your own demonstration, and upload the final demo/GitHub links to SkillWallet. A Tableau `.twb/.twbx` file and a real recording cannot be truthfully pre-created without running Tableau and recording your screen.

## 5. Suggested project scope
Problem: identify how India's EV registrations changed over time, which vehicle categories and manufacturers contribute most, and how public charging infrastructure is distributed across states.

Questions:
- How have monthly registrations changed from 2001 to August 2024?
- Which vehicle categories contribute most to registrations?
- Which manufacturers lead annual reported sales from 2015-2024?
- How does state-wise public charging infrastructure vary?
- Which states host the listed EV makers?

## 6. Run SQL manually
Use DB Browser for SQLite or SQLite CLI to open `ev_market.db`. Run the queries in `sql/analysis_queries.sql`.
