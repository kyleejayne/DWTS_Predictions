import pandas as pd

df = pd.read_csv(r"C:\Users\erika\OneDrive\Desktop\DATA 5600\Project2\data5600-project2\project_code\DataCleaning\dancing_with_the_stars_cleaned.csv")

industry = df['celebrity_industry'].unique()
print(industry)

