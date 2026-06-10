import pandas as pd
import numpy as np  
import matplotlib.pyplot as plt
import seaborn as sns   
# Load the dataset
data = pd.read_csv('supply_chain_raw.csv')  
# Display the first few rows of the dataset
print(data.head())  

# Fill Discount with 0 if it is missing
data['Discount'] = data['Discount'].fillna(0)

# Filling missing values in Carrier with Unspecified
data['Carrier'] = data['Carrier'].fillna('Unspecified')

# Check for missing values
print(data.isnull().sum())  
     

# Fill Discount with 0 if it is missing
data['Discount'] = data['Discount'].fillna(0)

# Filling missing values in Carrier with Unspecified
data['Carrier'] = data['Carrier'].fillna('Unspecified')

data.to_csv('supply_chain_cleaned.csv', index=False)


