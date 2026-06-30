import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from sqlalchemy import create_engine

DATABASE_URL = 'mysql+pymysql://root:Kitale2026@127.0.0.1:3306/supply_chain_db'
engine = create_engine(DATABASE_URL)

print(" Starting MySql data generation pipeline ..")

suppliers = {
    'Supplier_ID' : [f'SUP-{i:03d}' for i in range(1, 11)],
    'Supplier_Name': ['Apex Logistics' ,'Global Sourcing Corp' ,'Zenith Mfg','Delta Trade', 'Beacon Goods' ,'Pacific Rim Dist','Atlas  supply','Vanguard Industrial', 'Nova Freight', 'Summit Ltd'],
    'Country' : ['USA', 'China', 'Germany', 'Vietnam','Mexico','Canada','India', 'Taiwan' ,'Brazil', 'UK'],
    'Contracted_Lead_Time_Days' :[5,14,10,21,7,4,18,12,16,8],
    'Reliability_Rating' : [0.95, 0.78, 0.92, 0.72, 0.88, 0.96, 0.81, 0.89, 0.75, 0.91]
    
}
df_suppliers = pd.DataFrame(suppliers)

categories = {
    'Electronics' : ['Smartphones', 'laptops', 'Audio Accesories', 'Chargers'],
    'Apparel' : ['Jackets', 'T-Shirts', 'Footwear', 'Activewear'],
    'Home Goods' :['Kitchenware', 'Bedding', 'Lighting', 'Decor']
    
}
np.random.seed(42)
sku_list =[]
product_data = []

for i in range(1, 101):
    cat = np.random.choice(list(categories.keys()))
    sub_cat = np.random.choice(categories[cat])
    sku = f"SKU-{cat[:3].upper()}-{i:04d}"
    sku_list.append(sku)
    cost_price = round(np.random.uniform(5.0, 500.0), 2)
    selling_price = round(cost_price * np.random.uniform(1.3, 2.5), 2)
    safety_stock = np.random.randint(20, 150)
    reorder_point = safety_stock + np.random.randint(15, 80)
    

    product_data.append([
    sku, f"Product Model {i}", cat, sub_cat, cost_price,
    
    selling_price, reorder_point, safety_stock, np.random.choice(df_suppliers['Supplier_ID'])
    
    
])
    
df_products = pd.DataFrame(product_data, columns=[
    'SKU' , 'Product_Name' , 'Category' , 'Sub_Category' , 'Cost_Price','Selling_Price', 'Reorder_Point', 'Safety_Stock_Level' , 'Preffered_Supplier_ID'
    
])


start_date = datetime(2026, 1, 1)
end_date = datetime(2026, 6, 20)
date_list = [start_date + timedelta(days=x)  for x in range((end_date-start_date).days + 1)]


sales_records = []
inventory_records = []


inventory_state = {sku: np.random.randint(100, 500) for sku in sku_list}

for current_date in date_list:
    date_str = current_date.strftime('%y-%m-%d')
    
    for sku in sku_list:
        prod_row = df_products[df_products['SKU'] == sku].iloc[0]
        
        base_demand = np.random.randint(2, 15) if prod_row['Category'] == 'Electronics' else np.random.randint(5, 30)
        
        units_sold = int(np.clip(np.random.normal(base_demand, scale=3) , 0, inventory_state[sku]))
        
        if units_sold > 0:
            sales_records.append([
                f"ORD--{current_date.strftime('%y%m%d')}-{np.random.randint(1000,9999)}",
                date_str,
                sku,
                units_sold,
                prod_row['Selling_Price']
                
            ])
            
            inventory_state[sku] -= units_sold
            
            units_ordered = 0
            if inventory_state[sku] <= prod_row['Reorder_Point']:
                units_ordered =prod_row['Safety_Stock_Level'] * 3
                inventory_state[sku] += units_ordered 
                
                inventory_records.append([
                    date_str, sku, inventory_state[sku], units_ordered
                ])
df_sales  = pd.DataFrame(sales_records, columns=['Order_Id', 'Order_Date', 'SKU', 'Units_Sold','Selling_Price']) 
df_inventory = pd.DataFrame(inventory_records, columns=['Snapshot_Date' ,'SKU', 'Stock_On_Hand', 'Units_Ordered'])

print(" Streaming tables to MySql database ")
df_suppliers.to_sql('dim_supplier', engine , if_exists='replace', index=False)
df_products.to_sql( 'dim_products', engine , if_exists='replace', index=False)

df_inventory.to_sql( 'fact_inventory_daily', engine , if_exists='replace', index=False)
df_sales.to_sql('fact_sales_orders' , engine, if_exists='replace', index=False)
print("Success Data successfully written to MySql tables")


                
##  you need to create a database in mysql workbench and name it supply_chain_db then you run the code 


