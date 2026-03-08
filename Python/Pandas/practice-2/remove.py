import pandas as pd 

data = {
    "Name": ["Ram", "Shyam", "Ghanshyam", "Dhanshyam", "Aditi", "Jagdish", "Raj", "Simran", "Rahat", "Sumi", "Arif", "Nabila"],
    "Age": [28, 34, 22, 30, 29, 40, 25, 32, 27, 31, 24, 29],
    "Salary": [50000, 60000, 45000, 52000, 49000, 70000, 48000, 58000, 55000, 51000, 43000, 57000],
    "Performance Score": [85, 90, 78, 92, 88, 95, 80, 89, 91, 84, 79, 87]
}

df = pd.DataFrame(data)
print( 'Before removing column')
print(df)


df.drop(columns=['Performance Score'],inplace=True)
print( 'After removing column')
print(df)