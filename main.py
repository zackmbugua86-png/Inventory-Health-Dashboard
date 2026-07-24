from analysis import analyze_dataset
from dataloader import load_inventory
from inspection import inspect_dataset
from clean import clean_dataset
from export import export_analysis

df = load_inventory()

#print(df)
df = clean_dataset(df)
#export_clean_data(df)
#inspect_dataset(df)
#print("\nAFTER CLEANING")
#inspect_dataset(df)
#print(df)
#analyze_dataset(df)
export_analysis(df)


    
