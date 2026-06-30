ALTER TABLE dim_supplier MODIFY Supplier_ID VARCHAR(50);
alter table dim_supplier add primary key (Supplier_ID);

alter table dim_products add primary key (SKU(25));

