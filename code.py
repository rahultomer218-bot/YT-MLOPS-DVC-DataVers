import pandas as pd
import os

data = {
    'name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'age': [25, 30, 35, 40, 45],
    'city': ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix']
}

df = pd.DataFrame(data)

# New entries
new_entries = pd.DataFrame([
    {'name': 'Frank', 'age': 50, 'city': 'San Francisco'},
    {'name': 'Grace', 'age': 28, 'city': 'Seattle'}
])
df = pd.concat([df, new_entries], ignore_index=True)

data_dir = 'data'
os.makedirs(data_dir, exist_ok=True)
file_path = os.path.join(data_dir, 'sample_data.csv')
df.to_csv(file_path, index=False)
print(f"Data saved to {file_path}")