# Performance and quality testing record

Fill this in after running the project. Do not estimate or fabricate the values.

| Test | How to measure | Actual result |
|---|---|---|
| Monthly table rows | `SELECT COUNT(*) FROM monthly_registrations;` | |
| Manufacturer table rows | `SELECT COUNT(*) FROM manufacturer_sales;` | |
| Charging state rows | `SELECT COUNT(*) FROM charging_infrastructure;` | |
| Database size | File Properties for `ev_market.db` | |
| Ingestion time | Time `python ingest.py` from start to finish | |
| Flask initial load | Browser DevTools Network, localhost page request | |
| `/api/annual` response | Browser DevTools Network | |
| `/api/manufacturers?year=2024` response | Browser DevTools Network | |
| Year filter response | Time until chart updates | |
| Unique visualizations | Count distinct Tableau worksheets | |
| Calculated fields | Count fields in Tableau data pane | |
| Mobile layout | Browser responsive mode at ~390px width | |
| Tablet layout | Browser responsive mode at ~768px width | |

## Acceptance checks
- [ ] All five source files downloaded and source attribution retained.
- [ ] Invalid zero-date row excluded.
- [ ] Manufacturer sales unpivoted correctly.
- [ ] Database tables and indexes created.
- [ ] SQL queries execute without errors.
- [ ] Tableau worksheets and filters work.
- [ ] Dashboard labels show data period and limitations.
- [ ] Four story points created.
- [ ] Flask app loads and endpoints return JSON.
- [ ] Tableau embed tested, if published.
- [ ] Video recorded and documentation updated.
