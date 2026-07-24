# ========================================
# DATASET OVERVIEW
# ========================================

def show_columns(df):
    print(df.columns)

def show_shape(df):
    print(df.shape)

def show_data_types(df):
    print(df.dtypes)

def show_null_counts(df):
    print(df.isnull().sum())

# ========================================
# CONSISTENCY
# ========================================

# Returns all unique categories
def show_unique_categories(df):
    return df["Category"].unique()


# Returns all unique suppliers
def show_unique_suppliers(df):
    return df["Supplier"].unique()

def show_null_rows(df):
    return df[df.isnull().any(axis=1)]

def inspect_dataset(df):
    print("\n--- DATASET OVERVIEW ---")
    show_columns(df)
    show_shape(df)
    show_data_types(df)
    show_null_counts(df)

    print("\n--- CONSISTENCY ---")
    print("Unique Categories:", show_unique_categories(df))
    print("Unique Suppliers:", show_unique_suppliers(df))

    print("\n--- NULL ROWS ---")
    print(show_null_rows(df))