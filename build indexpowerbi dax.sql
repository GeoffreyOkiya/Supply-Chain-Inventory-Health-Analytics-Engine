SET SQL_SAFE_UPDATES = 0;

UPDATE fact_inventory_daily 
SET Snapshot_Date = DATE_FORMAT(STR_TO_DATE(RIGHT(Snapshot_Date, 8), '%m/%d/%y'), '%Y-%m-%d')
WHERE Snapshot_Date LIKE '%/%';

SET SQL_SAFE_UPDATES = 1;


alter table fact_inventory_daily modify Snapshot_Date date;
create index idx_sales_date ON fact_sales_orders(Order_Date(10));
create index idx_inventory_date on fact_inventory_daily(Snapshot_Date);
