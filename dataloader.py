import pandas as pd

def load_inventory():
    df = pd.read_excel("Inventory.xlsx")
    return df