import pandas as pd

def analyze_geospatial_expansion(sales_data_path, store_locations_path):
    # 1. Load Sales Logs and Existing Store Locations
    df_sales = pd.read_csv(sales_data_path)
    df_stores = pd.read_csv(store_locations_path)
    
    # 2. Aggregate Sales by Geographic Region (Zip Code / State)
    regional_sales = df_sales.groupby(['state', 'zip_code'])['sales_amount'].sum().reset_index()
    
    # 3. Identify Regions with High Sales Demand
    high_demand_zones = regional_sales[regional_sales['sales_amount'] >= 25000]
    
    # 4. Cross-reference with Existing Store Presence to Find "Storeless Demand"
    # Filter out regions that already contain operational stores
    existing_store_zips = df_stores['zip_code'].unique()
    expansion_targets = high_demand_zones[~high_demand_zones['zip_code'].isin(existing_store_zips)]
    
    # 5. Sort to find the Top 3 optimal locations for new store expansion
    top_3_expansion_locations = expansion_targets.sort_values(by='sales_amount', ascending=False).head(3)
    
    print("--- Top 3 Recommended Expansion Locations (Storeless Demand) ---")
    print(top_3_expansion_locations)
    
    return top_3_expansion_locations

# Script models geospatial popularity matching high target regions