# End-to-end project demonstration script (about 5-7 minutes)

**Opening (20 sec):** "This project is Electric Vehicle Market Performance & Insights. It explores historical EV registrations, manufacturer sales and public charging infrastructure in India."

**Problem (40 sec):** Explain why these datasets are useful and state the questions the project answers.

**Data collection (60 sec):** Show the five source CSVs, the source attribution, and run `python ingest.py`. Explain the date coverage and that charging/maker-location data are snapshots.

**Database and SQL (60 sec):** Open `ev_market.db` in DB Browser for SQLite. Show the five tables, indexes and run two queries from `sql/analysis_queries.sql`.

**Preparation (45 sec):** Show the wide manufacturer file and explain unpivoting Year columns into Year/Sales rows, date parsing, numeric conversion and invalid-row removal.

**Tableau (90 sec):** Show the worksheets, filters, dashboard and four story points. Explain one insight from each view, using values visible in the workbook.

**Flask integration (45 sec):** Start `python app.py`, open localhost, demonstrate the responsive dashboard and manufacturer-year selector. If Tableau has been published, show the embedded view.

**Testing (30 sec):** Show measured ingestion time, database size, row counts, page-load time and responsive screenshots from the testing checklist.

**Closing (20 sec):** Summarise the main verified findings, dataset limitations and one future improvement.

Record your own screen and voice. Do not claim that a step was completed if you have not run it.
