# Tableau workbook build guide

## Data connections
Use **Text File** to connect to:
- `data/processed/ev_market_tableau.csv` (monthly registrations, long format)
- `data/processed/manufacturer_sales_tableau.csv`
- `data/processed/state_infrastructure.csv`
- `data/processed/manufacturer_locations.csv`

Keep the extracts separate initially. If relating tables, use clear keys and avoid joining monthly registrations to manufacturer rows directly because their grains differ.

## Recommended worksheets (at least 7 unique visualizations)
1. **Annual registrations trend**: Columns `YEAR(Date)`; Rows `SUM(Registrations)`; line chart.
2. **Monthly registrations trend**: Columns `MONTH(Date)`; Rows `SUM(Registrations)`; line chart; add Year filter.
3. **Vehicle category contribution**: Vehicle_Category vs SUM(Registrations); horizontal bar chart.
4. **Top manufacturers**: Manufacturer vs SUM(Sales); filter Year; sort descending; Top 10.
5. **Manufacturer market share**: Manufacturer vs SUM(Sales); quick table calculation Percent of Total; bar or treemap.
6. **Charging stations by state**: State vs SUM(Operational_Charging_Stations); horizontal bar chart.
7. **Listed makers by state**: State vs COUNTD(Manufacturer); map if geographic roles resolve, otherwise bar chart.
8. **Infrastructure and maker presence**: scatter plot, x = listed makers, y = charging stations, label State.

## Calculated fields
**Year**
`YEAR([Date])`

**Month Label**
`DATENAME('month',[Date])`

**Total Registrations**
`SUM([Registrations])`

**Manufacturer Sales**
`SUM([Sales])`

**Market Share**
`SUM([Sales]) / TOTAL(SUM([Sales]))`
Set table calculation to compute using Manufacturer.

**YoY Growth %** (on annual trend)
`(SUM([Registrations]) - LOOKUP(SUM([Registrations]), -1)) / ABS(LOOKUP(SUM([Registrations]), -1))`
Format as percentage. First year is null. Ensure the table is sorted ascending by Year.

**Charging Points per Listed Maker**
`SUM([Operational_Charging_Stations]) / NULLIF(COUNTD([Manufacturer]),0)`
Only use this calculation on a correctly related state-level data source. If the data model causes duplicated station values, pre-aggregate maker counts by state first.

## Dashboard design
Create a 16:9 dashboard (e.g. 1200 x 750) with:
- Header/title and subtitle stating data period.
- KPI cards: total registrations, latest complete year, top manufacturer, charging points.
- Main trend chart taking about half the width.
- Category mix and manufacturer leaderboard below.
- Separate infrastructure view with state filter.
- Filters: Year, Vehicle Category, Manufacturer, State where applicable.
- Use consistent typography, restrained colours, readable labels, and tooltips with source/period.
- Test at desktop and tablet widths. Tableau Public embed is not guaranteed to resize perfectly; use the web page container and test on phone.

## Story: 4 scenes
1. **Market take-off**: annual registrations trend and the change in growth over time.
2. **Which segments move the market?**: category contribution chart.
3. **Who competes?**: top manufacturers and market share for selected year.
4. **Can infrastructure keep pace?**: state charging points vs listed maker presence.

Add a short caption to each story point. Do not claim causal relationships from these descriptive charts.

## Publish and embed
Publish to Tableau Public only if the data and workbook are allowed to be public. Copy the embed URL and run Flask with:
`set TABLEAU_EMBED_URL=https://public.tableau.com/views/YourWorkbook/YourDashboard?:showVizHome=no`
Then run `python app.py`. Replace the example URL with your real published view URL.
