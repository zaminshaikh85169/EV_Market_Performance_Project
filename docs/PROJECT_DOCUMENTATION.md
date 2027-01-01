# Project Documentation
## Electric Vehicle Market Performance & Insights

### 1. Problem understanding
India's EV ecosystem includes multiple vehicle categories, manufacturers and charging infrastructure providers. The information is spread across separate datasets, making it difficult to inspect market growth, manufacturer competition and state-level infrastructure distribution together.

**Objective:** create a repeatable data pipeline and interactive analytics dashboard to explore historical EV registrations, annual manufacturer sales and public charging infrastructure distribution.

### 2. Scope and research questions
- What is the historical trend in monthly EV registrations?
- Which vehicle categories contribute most?
- Which manufacturers report the highest annual sales in the available dataset?
- How are operational public charging points distributed across states?
- How does the listed location of manufacturers compare with charging infrastructure?

### 3. Data collection and extraction
Five CSV files are collected by `ingest.py` from a public GitHub repository that attributes the underlying market dataset to Kaggle's India EV Market Data 2001-2024:
1. Monthly registrations by vehicle class (2001-August 2024).
2. Annual manufacturer sales by category (2015-2024, wide format).
3. Operational public charging points by state.
4. Selected EV manufacturer locations.
5. Total registrations by vehicle class for context.

The charging and location files are snapshots/reference lists and do not share the exact time grain of the registration and sales datasets. The report must state this limitation.

### 4. Data storage and SQL
The pipeline creates `ev_market.db` with five tables:
- `monthly_registrations`
- `manufacturer_sales`
- `charging_infrastructure`
- `manufacturer_locations`
- `vehicle_class_totals`

Indexes are created for dates, categories, manufacturers, years and states. SQL examples for aggregations, rankings, year-on-year growth and state comparisons are in `sql/analysis_queries.sql`.

### 5. Data preparation
- Remove the known invalid zero-date row from monthly registrations.
- Parse dates using day-month-year format.
- Convert registration counts and sales to numeric values.
- Convert manufacturer sales from wide year columns to a long Year/Sales structure.
- Remove null manufacturer/year rows and negative values.
- Convert comma-separated vehicle-class totals into numeric values.
- Remove duplicate manufacturer-location records.
- Export clean, Tableau-ready CSVs.

### 6. Visual analytics
The Tableau plan includes eight distinct worksheets: annual trend, monthly trend, category contribution, manufacturer ranking, market share, charging stations by state, listed makers by state, and infrastructure-versus-maker scatter plot.

### 7. Dashboard
The dashboard should present KPI cards, time trends, category mix, manufacturer ranking and state infrastructure. Filters should include year, category, manufacturer and state where relevant. A separate responsive Flask page is included as a companion interface and can embed the published Tableau view.

### 8. Story
Four story scenes are proposed:
1. Market take-off.
2. Vehicle-category contribution.
3. Manufacturer competition.
4. Charging infrastructure distribution.

### 9. Performance testing
Record the actual measurements after running on the target laptop:
- Rows loaded in each table.
- Database file size.
- Ingestion time.
- Dashboard initial-load time.
- API response time for each endpoint.
- Filter interaction response time.
- Number of calculated fields.
- Number of worksheets/graphs.
- Test at desktop, tablet and mobile viewport widths.

Do not invent performance results. Add screenshots and measured values after testing.

### 10. Web integration
Flask exposes JSON endpoints backed by SQLite and renders a responsive dashboard. Tableau embedding is optional and requires publishing a real Tableau workbook and setting `TABLEAU_EMBED_URL`.

### 11. Conclusion template
Use the charts to describe the registration trend, dominant vehicle categories, manufacturer ranking and state infrastructure distribution. Distinguish correlation from causation and mention dataset date limitations. Add only findings verified from your own workbook.

### 12. Future scope
Add refreshed official datasets, a documented data dictionary, more complete state-level registration data, charging-station coordinates, EV pricing and battery specifications, and scheduled data refresh.
