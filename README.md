# Supply-Chain-Inventory-Health-Analytics-Engine

Project Overview
This project is an end-to-end data engineering and business intelligence solution designed to optimize inventory health, minimize stockouts, and streamline supply chain logistics. 

Instead of just looking at historical sales, this engine models daily inventory states, flags reorder risks, and calculates safety stock metrics to drive actionable business decisions.

###  Tech Stack
* **Data Pipeline:** Python (Pandas, NumPy, SQLAlchemy)
* **Database:** MySQL Workbench (Relational Storage & Data Warehousing)
* **BI & Analytics:** Power BI (DAX, Data Modeling, Dashboarding)

---

## Data Architecture & Star Schema
The pipeline automatically generates synthetic, highly correlated supply chain data and streams it into a structured MySQL database (`supply_chain_db`). From there, the data is transformed into an analytical **Star Schema** within Power BI to optimize query performance and reporting flexibility.

### Data Model Structure:
    ***Fact Tables:**
  * `fact_sales_orders` – Tracks daily transactional sales, quantities sold, and revenue.
  * `fact_inventory_daily` – Captures periodic inventory snapshots, stock-on-hand levels, and replenishment orders.
* **Dimension Tables:**
  * `dim_products` – Product metadata, cost/selling prices, safety stock configurations, and preferred suppliers.
  * `dim_supplier` – Lead times, geographic locations, and supplier reliability ratings.

---

##  Key Business Insights & Features Developed
Using advanced DAX modeling in Power BI, the dashboard surfaces critical operational metrics:
* **Inventory Health Monitoring:** Real-time visibility into current Stock-on-Hand vs. Safety Stock Levels.
* **Replenishment Triggers:** Automated alerts highlighting products that have breached their Reorder Points.
* **Supplier Performance Analysis:** Correlating actual lead times and supplier reliability scores against stockout frequencies to optimize the procurement pipeline.
* **Financial Impact Metrics:** Tracking locked-up working capital in slow-moving inventory vs. potential revenue loss from stockouts.

## How to Run Locally
1. **Database Setup:** Open MySQL Workbench and execute:
   ```sql
   CREATE DATABASE supply_chain_db;
