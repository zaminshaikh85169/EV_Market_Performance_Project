-- Logical schema (the Python ingestion pipeline creates equivalent SQLite tables).
CREATE TABLE monthly_registrations (
  Date TEXT, Vehicle_Category TEXT, Registrations INTEGER, Year INTEGER, Month INTEGER
);
CREATE TABLE manufacturer_sales (
  Vehicle_Category TEXT, Manufacturer TEXT, Year INTEGER, Sales INTEGER
);
CREATE TABLE charging_infrastructure (
  State TEXT PRIMARY KEY, Operational_Charging_Stations INTEGER
);
CREATE TABLE manufacturer_locations (
  Manufacturer TEXT, City TEXT, State TEXT
);
CREATE TABLE vehicle_class_totals (
  Vehicle_Class TEXT PRIMARY KEY, Total_Registration INTEGER
);
