def products_per_category(df):
    return df["Category"].value_counts()

def category_value(df):

    df = df.copy()

    df["Inventory Value"] = df["Stock"] * df["Cost"]

    result = df.groupby("Category")["Inventory Value"].sum()
    result = result.sort_values(ascending=False)
    return result.map(lambda x: f"Ksh {x:,.2f}")

def top_profit_margin(df):

    df = df.copy()

    df["Profit Margin"] = (
        (df["Selling Price"] - df["Cost"])
        / df["Selling Price"]
    ) * 100

    result = df[
        ["Product", "Category", "Profit Margin"]
    ].sort_values("Profit Margin", ascending=False)

    return result.head(5)

def supplier_rankings(df):

    result = df.groupby("Supplier")["Product"].count()

    result = result.sort_values(ascending=False)

    return result
    

def analyze_dataset(df):
    print("\nPRODUCTS PER CATEGORY")
    print(products_per_category(df))

    print("\nINVENTORY VALUE BY CATEGORY")
    print(category_value(df))
    
    print("\nTOP 5 PRODUCTS BY PROFIT MARGIN")
    print(top_profit_margin(df))
    print("\nSUPPLIER RANKINGS")
    print(supplier_rankings(df))