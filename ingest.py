from pathlib import Path
import sqlite3
import urllib.request
import pandas as pd

BASE = Path(__file__).resolve().parent
RAW = BASE / "data" / "raw"
OUT = BASE / "data" / "processed"
DB = BASE / "ev_market.db"
RAW.mkdir(parents=True, exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)

SOURCES = {
    "ev_category_monthly.csv": "https://raw.githubusercontent.com/RutujaSPawar04/India-EV-Market-Intelligence-PowerBI/main/ev_cat_01-24.csv",
    "manufacturer_sales_wide.csv": "https://raw.githubusercontent.com/RutujaSPawar04/India-EV-Market-Intelligence-PowerBI/main/ev_sales_by_makers_and_cat_15-24.csv",
    "charging_stations.csv": "https://raw.githubusercontent.com/RutujaSPawar04/India-EV-Market-Intelligence-PowerBI/main/OperationalPC.csv",
    "maker_locations.csv": "https://raw.githubusercontent.com/RutujaSPawar04/India-EV-Market-Intelligence-PowerBI/main/EV%20Maker%20by%20Place.csv",
    "vehicle_class_totals.csv": "https://raw.githubusercontent.com/RutujaSPawar04/India-EV-Market-Intelligence-PowerBI/main/Vehicle%20Class%20-%20All.csv",
}

def download_sources():
    for name, url in SOURCES.items():
        dest = RAW / name
        if not dest.exists() or dest.stat().st_size == 0:
            print(f"Downloading {name}...")
            req = urllib.request.Request(url, headers={"User-Agent": "EV-Market-Analytics-Student-Project"})
            with urllib.request.urlopen(req, timeout=60) as response, open(dest, "wb") as f:
                f.write(response.read())
        print(f"Ready: {dest}")

def load_and_transform():
    # Monthly category registrations: remove the known zero-date garbage row.
    monthly = pd.read_csv(RAW / "ev_category_monthly.csv", encoding="utf-8-sig")
    monthly = monthly[monthly["Date"].astype(str).str.match(r"\d{2}-\d{2}-\d{4}", na=False)].copy()
    monthly["Date"] = pd.to_datetime(monthly["Date"], format="%d-%m-%Y", errors="coerce")
    monthly = monthly.dropna(subset=["Date"])
    category_cols = [c for c in monthly.columns if c != "Date"]
    monthly[category_cols] = monthly[category_cols].apply(pd.to_numeric, errors="coerce").fillna(0)
    monthly_long = monthly.melt(id_vars=["Date"], var_name="Vehicle_Category", value_name="Registrations")
    monthly_long["Year"] = monthly_long["Date"].dt.year
    monthly_long["Month"] = monthly_long["Date"].dt.month
    monthly_long["Registrations"] = monthly_long["Registrations"].astype("int64")
    monthly_long = monthly_long[monthly_long["Registrations"] >= 0]

    # Manufacturer data: unpivot year columns into a tidy table.
    makers = pd.read_csv(RAW / "manufacturer_sales_wide.csv", encoding="utf-8-sig")
    makers.columns = [str(c).strip() for c in makers.columns]
    maker_long = makers.melt(id_vars=["Cat", "Maker"], var_name="Year", value_name="Sales")
    maker_long["Year"] = pd.to_numeric(maker_long["Year"], errors="coerce")
    maker_long["Sales"] = pd.to_numeric(maker_long["Sales"], errors="coerce").fillna(0)
    maker_long = maker_long.dropna(subset=["Year"])
    maker_long["Year"] = maker_long["Year"].astype(int)
    maker_long["Sales"] = maker_long["Sales"].astype("int64")
    maker_long = maker_long.rename(columns={"Cat": "Vehicle_Category", "Maker": "Manufacturer"})
    maker_long = maker_long[(maker_long["Sales"] >= 0) & (maker_long["Manufacturer"].notna())]

    charging = pd.read_csv(RAW / "charging_stations.csv", encoding="utf-8-sig")
    charging.columns = ["State", "Operational_Charging_Stations"]
    charging["Operational_Charging_Stations"] = pd.to_numeric(charging["Operational_Charging_Stations"], errors="coerce").fillna(0).astype(int)

    locations = pd.read_csv(RAW / "maker_locations.csv", encoding="utf-8-sig")
    locations.columns = ["Manufacturer", "City", "State"]
    locations = locations.dropna().drop_duplicates()

    vehicle_class = pd.read_csv(RAW / "vehicle_class_totals.csv", encoding="utf-8-sig")
    vehicle_class.columns = ["Vehicle_Class", "Total_Registration"]
    vehicle_class["Total_Registration"] = (vehicle_class["Total_Registration"].astype(str)
        .str.replace(",", "", regex=False).str.replace(" ", "", regex=False))
    vehicle_class["Total_Registration"] = pd.to_numeric(vehicle_class["Total_Registration"], errors="coerce").fillna(0).astype("int64")

    return monthly_long, maker_long, charging, locations, vehicle_class

def create_database(tables):
    monthly, makers, charging, locations, vehicle_class = tables
    if DB.exists():
        DB.unlink()
    with sqlite3.connect(DB) as conn:
        monthly.to_sql("monthly_registrations", conn, index=False)
        makers.to_sql("manufacturer_sales", conn, index=False)
        charging.to_sql("charging_infrastructure", conn, index=False)
        locations.to_sql("manufacturer_locations", conn, index=False)
        vehicle_class.to_sql("vehicle_class_totals", conn, index=False)
        conn.executescript("""
        CREATE INDEX idx_monthly_date ON monthly_registrations(Date);
        CREATE INDEX idx_monthly_category ON monthly_registrations(Vehicle_Category);
        CREATE INDEX idx_maker_year ON manufacturer_sales(Year);
        CREATE INDEX idx_maker_name ON manufacturer_sales(Manufacturer);
        CREATE INDEX idx_charging_state ON charging_infrastructure(State);
        """)
    # Tableau-friendly flat extracts
    monthly.to_csv(OUT / "ev_market_tableau.csv", index=False)
    makers.to_csv(OUT / "manufacturer_sales_tableau.csv", index=False)
    charging.to_csv(OUT / "state_infrastructure.csv", index=False)
    locations.to_csv(OUT / "manufacturer_locations.csv", index=False)
    vehicle_class.to_csv(OUT / "vehicle_class_totals.csv", index=False)
    print("Database and Tableau extracts created.")

if __name__ == "__main__":
    download_sources()
    create_database(load_and_transform())
    print(f"Done. Database: {DB}")
