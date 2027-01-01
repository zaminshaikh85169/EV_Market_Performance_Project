from flask import Flask, render_template, jsonify, request
import sqlite3, os
from pathlib import Path

BASE = Path(__file__).resolve().parent
DB = BASE / "ev_market.db"
app = Flask(__name__)

def query(sql, params=()):
    if not DB.exists():
        return []
    with sqlite3.connect(DB) as con:
        con.row_factory = sqlite3.Row
        return [dict(r) for r in con.execute(sql, params).fetchall()]

@app.route("/")
def home():
    if not DB.exists():
        return ("Database not found. Run <code>python ingest.py</code> first.", 503)
    embed_url = os.getenv("TABLEAU_EMBED_URL", "")
    return render_template("index.html", embed_url=embed_url)

@app.route("/api/summary")
def summary():
    monthly = query("SELECT SUM(Registrations) n, MIN(Year) first_year, MAX(Year) last_year FROM monthly_registrations")
    makers = query("SELECT COUNT(DISTINCT Manufacturer) n FROM manufacturer_sales")
    stations = query("SELECT SUM(Operational_Charging_Stations) n FROM charging_infrastructure")
    return jsonify({
        "total_registrations": monthly[0]["n"] or 0,
        "period": f'{monthly[0]["first_year"]}–{monthly[0]["last_year"]}',
        "manufacturers": makers[0]["n"] or 0,
        "charging_stations": stations[0]["n"] or 0
    })

@app.route("/api/annual")
def annual():
    return jsonify(query("""SELECT Year, SUM(Registrations) AS Registrations
        FROM monthly_registrations GROUP BY Year ORDER BY Year"""))

@app.route("/api/categories")
def categories():
    return jsonify(query("""SELECT Vehicle_Category, SUM(Registrations) AS Registrations
        FROM monthly_registrations GROUP BY Vehicle_Category
        ORDER BY Registrations DESC LIMIT 12"""))

@app.route("/api/manufacturers")
def manufacturers():
    year = request.args.get("year", "2024")
    try: year = int(year)
    except ValueError: year = 2024
    return jsonify(query("""SELECT Manufacturer, SUM(Sales) AS Sales
        FROM manufacturer_sales WHERE Year=? GROUP BY Manufacturer
        ORDER BY Sales DESC LIMIT 10""", (year,)))

@app.route("/api/states")
def states():
    return jsonify(query("""WITH makers AS (
        SELECT State, COUNT(DISTINCT Manufacturer) AS Listed_Makers
        FROM manufacturer_locations GROUP BY State
    )
    SELECT c.State, c.Operational_Charging_Stations,
           COALESCE(m.Listed_Makers,0) AS Listed_Makers
    FROM charging_infrastructure c LEFT JOIN makers m ON c.State=m.State
    ORDER BY c.Operational_Charging_Stations DESC"""))

if __name__ == "__main__":
    app.run(debug=True)
