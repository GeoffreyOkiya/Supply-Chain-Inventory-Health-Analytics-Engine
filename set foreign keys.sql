alter TABLE fact_inventory_daily MODIFY SKU VARCHAR(50);
alter table fact_sales_orders add constraint fk_sales_sku  foreign key (SKU) references dim_products(SKU);
alter table fact_inventory_daily add constraint fk_inv_sku  foreign key (SKU) references dim_products(SKU);
alter table dim_products add constraint fk_prod_supplier foreign key (Preferred_Supplier_ID) references dim_supplier(Supplier_ID);
