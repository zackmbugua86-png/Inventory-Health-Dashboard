#def export_clean_data(df):

    #df.to_excel("output/clean_inventory.xlsx", index=False)

    #print("Cleaned dataset exported successfully.")

import pandas as pd

from analysis import category_value, products_per_category, supplier_rankings, top_profit_margin

def export_analysis(df):

    with pd.ExcelWriter("output/Inventory_Report.xlsx") as writer:
        products_per_category(df).to_excel( 
    writer,
    sheet_name="Products per Category"
)
        category_value(df).to_excel(
    writer, sheet_name="Category Value"
        )
        top_profit_margin(df).to_excel(
    writer, sheet_name="Top Profit Margin"
        )
        supplier_rankings(df).to_excel(
    writer, sheet_name="Supplier Rankings"
        )  
        pass