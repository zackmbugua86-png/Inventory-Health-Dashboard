def standardize_category_case(df):
    df = df.copy()
    df["Category"] = df["Category"].str.title()
    return df

def trim_category_spaces(df):
    df = df.copy()
    df["Category"] = df["Category"].str.strip()
    return df

def fix_category_spelling(df):
    df = df.copy()

    corrections = {
        "Diairy": "Dairy",
        "Hygene": "Hygiene"
    }

    df["Category"] = df["Category"].replace(corrections)

    return df

def fix_supplier_spelling(df):
    df = df.copy()

    corrections = {
        "Fresh Wholesal": "Fresh Wholesale",
    }

    df["Supplier"] = df["Supplier"].replace(corrections)

    return df

def fix_missing_stock(df):
    df = df.copy()

    df.loc[5, "Stock"] = 20

    return df

def fix_stock_data_type(df):
    df = df.copy()
    df["Stock"] = df["Stock"].astype(int)
    return df

def clean_dataset(df):

    df = standardize_category_case(df)
    df = trim_category_spaces(df)
    df = fix_category_spelling(df)
    df = fix_supplier_spelling(df)
    df = fix_missing_stock(df)
    df = fix_stock_data_type(df)
    return df
