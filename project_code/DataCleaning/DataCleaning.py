import pandas as pd
from pathlib import Path

# the imports you guys will need to run this
#uv add pandas openpyxl pathlib


# Folder containing this script
data_folder = Path(__file__).resolve().parent

#establish the pandas df
df = pd.read_csv(data_folder / "dancing_with_the_stars_dataset_csv.csv")

# Read the gender list
gender_df = pd.read_excel(
    data_folder / "celebrity_genders.xlsx",
    skiprows=5,
    usecols="A:B"
)
# Match names without capitalization or extra-space differences
gender_df["name_match"] = (
    gender_df["Celebrity (original)"].str.strip().str.lower()
)

gender_lookup = (gender_df.drop_duplicates("name_match")
    .set_index("name_match")["Gender"]
    .replace("Not confirmed", pd.NA))

df["Gender"] = df["Gender"].astype("string")
# Add genders for seasons 1–32
season_rows = df["season"].between(1, 32)

df.loc[season_rows, "Gender"] = (df.loc[season_rows, "celebrity_name"].str.strip().str.lower().map(gender_lookup))
# add in jojo siwa bc for some reason i missed it
df.loc[df["celebrity_name"].str.strip().str.lower() == "jojo siwa", "Gender"] = "Female"
# Show anyone whose gender is still missing
print(df.loc[season_rows & df["Gender"].isna(),["celebrity_name", "season"]])

# dropping columns
df = df.drop(columns = ['celebrity_homestate','week1_judge1_score',
       'week1_judge2_score', 'week1_judge3_score', 'week1_judge4_score','week2_judge1_score', 'week2_judge2_score', 'week2_judge3_score',
       'week2_judge4_score','week3_judge1_score', 'week3_judge2_score',
       'week3_judge3_score', 'week3_judge4_score','week4_judge1_score', 'week4_judge2_score',
       'week4_judge3_score', 'week4_judge4_score','week5_judge1_score', 'week5_judge2_score',
       'week5_judge3_score', 'week5_judge4_score','week6_judge1_score', 'week6_judge2_score',
       'week6_judge3_score', 'week6_judge4_score','week7_judge1_score', 'week7_judge2_score',
       'week7_judge3_score', 'week7_judge4_score','week8_judge1_score', 'week8_judge2_score',
       'week8_judge3_score', 'week8_judge4_score','week9_judge1_score', 'week9_judge2_score',
       'week9_judge3_score', 'week9_judge4_score','week10_judge1_score', 'week10_judge2_score',
       'week10_judge3_score', 'week10_judge4_score','week11_judge1_score',
       'week11_judge2_score', 'week11_judge3_score', 'week11_judge4_score'])

# these are used if we need to add stuff or look at it, just print(celebrity industry to double check that there arent too many gaps)
results = df['results'].unique()
placement = df['placement'].unique()
industry = df['celebrity_industry'].unique()
country = df['celebrity_homecountry'].unique()





# Add the new rows before identifying finalists
# for the average score we will round at the .5
# for the total score if two scores exist we will choose the higher one


# SEASON 33 ######################################################

# Joey Graziadei
df.loc[len(df)] = {
    'celebrity_name': 'Joey Graziadei',
    'ballroom_partner': 'Jenna Johnson',
    'celebrity_industry': 'TV Personality',
    'celebrity_homecountry': 'United States',
    'celebrity_age_during_season': 29,
    'season': 33,

    'week1_avg_judge_score': 7,
    'week2_avg_judge_score': 7,
    'week3_avg_judge_score': 9,
    'week4_avg_judge_score': 9,
    'week5_avg_judge_score': 9,
    'week6_avg_judge_score': 8,
    'week7_avg_judge_score': 10,
    'week8_avg_judge_score': 9,
    'week9_avg_judge_score': 9,
    'week10_avg_judge_score': 10,
    'week11_avg_judge_score': float("nan"),

    'week1_total_judge_score': 21,
    'week2_total_judge_score': 22,
    'week3_total_judge_score': 34,
    'week4_total_judge_score': 36,
    'week5_total_judge_score': 36,
    'week6_total_judge_score': 25,
    'week7_total_judge_score': 29,
    'week8_total_judge_score': 28,
    'week9_total_judge_score': 30,
    'week10_total_judge_score': 30,
    'week11_total_judge_score': float("nan"),

    'results':'1st Place',
    'placement': 1,
    'Gender': 'Male',
    'Finalist' : float("nan"),
    'FameScore': float("nan"),
    'Hotness Score' : float("nan"),
    'dance experience' : float("nan")
}
# Ilona Maher
df.loc[len(df)] = {
    'celebrity_name': 'Ilona Maher',
    'ballroom_partner': 'Alan Bersten',
    'celebrity_industry': 'Athlete',
    'celebrity_homecountry': 'United States',
    'celebrity_age_during_season': 28,
    'season': 33,

    'week1_avg_judge_score': 6,
    'week2_avg_judge_score': 7,
    'week3_avg_judge_score': 7,
    'week4_avg_judge_score': 8,
    'week5_avg_judge_score': 8,
    'week6_avg_judge_score': 9,
    'week7_avg_judge_score': 8,
    'week8_avg_judge_score': 9,
    'week9_avg_judge_score': 10,
    'week10_avg_judge_score': 10,
    'week11_avg_judge_score': float("nan"),

    'week1_total_judge_score': 18,
    'week2_total_judge_score': 21,
    'week3_total_judge_score': 20,
    'week4_total_judge_score': 24,
    'week5_total_judge_score': 24,
    'week6_total_judge_score': 27,
    'week7_total_judge_score': 24,
    'week8_total_judge_score': 29,
    'week9_total_judge_score': 29,
    'week10_total_judge_score': 30,
    'week11_total_judge_score': float("nan"),

    'results':'2nd Place',
    'placement': 2,
    'Gender': 'Female',
    'Finalist' : float("nan"),
    'FameScore': float("nan"),
    'Hotness Score' : float("nan"),
    'dance experience' : float("nan")
}
#Chandler Kinney
df.loc[len(df)] = {
    'celebrity_name': 'Chandler Kinney',
    'ballroom_partner': 'Brandon Armstrong',
    'celebrity_industry': 'Actor/Actress',
    'celebrity_homecountry': 'United States',
    'celebrity_age_during_season': 24,
    'season': 33,

    'week1_avg_judge_score': 8,
    'week2_avg_judge_score': 8,
    'week3_avg_judge_score': 9,
    'week4_avg_judge_score': 8,
    'week5_avg_judge_score': 9,
    'week6_avg_judge_score': 10,
    'week7_avg_judge_score': 10,
    'week8_avg_judge_score': 10,
    'week9_avg_judge_score': 10,
    'week10_avg_judge_score': 10,
    'week11_avg_judge_score': float("nan"),

    'week1_total_judge_score': 23,
    'week2_total_judge_score': 24,
    'week3_total_judge_score': 36,
    'week4_total_judge_score': 33,
    'week5_total_judge_score': 35,
    'week6_total_judge_score': 29,
    'week7_total_judge_score': 29,
    'week8_total_judge_score': 30,
    'week9_total_judge_score': 29,
    'week10_total_judge_score': 30,
    'week11_total_judge_score': float("nan"),

    'results':'3rd Place',
    'placement': 3,
    'Gender': 'Female',
    'Finalist' : float("nan"),
    'FameScore': float("nan"),
    'Hotness Score' : float("nan"),
    'dance experience' : float("nan")
}
# Stephen Nedoroscik 
df.loc[len(df)] = {
    'celebrity_name': 'Stephen Nedoroscik',
    'ballroom_partner': 'Rylee Arnold',
    'celebrity_industry': 'Athlete',
    'celebrity_homecountry': 'United States',
    'celebrity_age_during_season': 25,
    'season': 33,

    'week1_avg_judge_score': 7,
    'week2_avg_judge_score': 7,
    'week3_avg_judge_score': 8,
    'week4_avg_judge_score': 8,
    'week5_avg_judge_score': 9,
    'week6_avg_judge_score': 8,
    'week7_avg_judge_score': 9,
    'week8_avg_judge_score': 9,
    'week9_avg_judge_score': 9,
    'week10_avg_judge_score': 10,
    'week11_avg_judge_score': float("nan"),

    'week1_total_judge_score': 21,
    'week2_total_judge_score': 22,
    'week3_total_judge_score': 32,
    'week4_total_judge_score': 33,
    'week5_total_judge_score': 33,
    'week6_total_judge_score': 24,
    'week7_total_judge_score': 29,
    'week8_total_judge_score': 30,
    'week9_total_judge_score': 29,
    'week10_total_judge_score': 30,
    'week11_total_judge_score': float("nan"),

    'results':'4th Place',
    'placement': 4,
    'Gender': 'Male',
    'Finalist' : float("nan"),
    'FameScore': float("nan"),
    'Hotness Score' : float("nan"),
    'dance experience' : float("nan")
}

# Danny Amendola
df.loc[len(df)] = {
    'celebrity_name': 'Danny Amendola',
    'ballroom_partner': 'Witney Carson',
    'celebrity_industry': 'Athlete',
    'celebrity_homecountry': 'United States',
    'celebrity_age_during_season': 38,
    'season': 33,

    'week1_avg_judge_score': 7,
    'week2_avg_judge_score': 7,
    'week3_avg_judge_score': 8,
    'week4_avg_judge_score': 8,
    'week5_avg_judge_score': 9,
    'week6_avg_judge_score': 9,
    'week7_avg_judge_score': 10,
    'week8_avg_judge_score': 9,
    'week9_avg_judge_score': 9,
    'week10_avg_judge_score': 10,
    'week11_avg_judge_score': float("nan"),

    'week1_total_judge_score': 20,
    'week2_total_judge_score': 21,
    'week3_total_judge_score': 30,
    'week4_total_judge_score': 30,
    'week5_total_judge_score': 36,
    'week6_total_judge_score': 27,
    'week7_total_judge_score': 28,
    'week8_total_judge_score': 27,
    'week9_total_judge_score': 27,
    'week10_total_judge_score': 29,
    'week11_total_judge_score': float("nan"),

    'results': '5th Place',
    'placement': 5,
    'Gender': 'Male',
    'Finalist': float("nan"),
    'FameScore': float("nan"),
    'Hotness Score': float("nan"),
    'dance experience': float("nan")
}

# Dwight Howard
df.loc[len(df)] = {
    'celebrity_name': 'Dwight Howard',
    'ballroom_partner': 'Daniella Karagach',
    'celebrity_industry': 'Athlete',
    'celebrity_homecountry': 'United States',
    'celebrity_age_during_season': 38,
    'season': 33,

    'week1_avg_judge_score': 8,
    'week2_avg_judge_score': 8,
    'week3_avg_judge_score': 6,
    'week4_avg_judge_score': 8,
    'week5_avg_judge_score': 8,
    'week6_avg_judge_score': 8,
    'week7_avg_judge_score': 10,
    'week8_avg_judge_score': 9,
    'week9_avg_judge_score': float("nan"),
    'week10_avg_judge_score': float("nan"),
    'week11_avg_judge_score': float("nan"),

    'week1_total_judge_score': 22,
    'week2_total_judge_score': 22,
    'week3_total_judge_score': 23,
    'week4_total_judge_score': 29,
    'week5_total_judge_score': 29,
    'week6_total_judge_score': 24,
    'week7_total_judge_score': 28,
    'week8_total_judge_score': 26,
    'week9_total_judge_score': float("nan"),
    'week10_total_judge_score': float("nan"),
    'week11_total_judge_score': float("nan"),

    'results': 'Eliminated Episode 8',
    'placement': 6,
    'Gender': 'Male',
    'Finalist': float("nan"),
    'FameScore': float("nan"),
    'Hotness Score': float("nan"),
    'dance experience': float("nan")
}

# Phaedra Parks
df.loc[len(df)] = {
    'celebrity_name': 'Phaedra Parks',
    'ballroom_partner': 'Val Chmerkovskiy',
    'celebrity_industry': 'TV Personality',
    'celebrity_homecountry': 'United States',
    'celebrity_age_during_season': 50,
    'season': 33,

    'week1_avg_judge_score': 7,
    'week2_avg_judge_score': 7,
    'week3_avg_judge_score': 8,
    'week4_avg_judge_score': 7,
    'week5_avg_judge_score': 8,
    'week6_avg_judge_score': 8,
    'week7_avg_judge_score': float("nan"),
    'week8_avg_judge_score': float("nan"),
    'week9_avg_judge_score': float("nan"),
    'week10_avg_judge_score': float("nan"),
    'week11_avg_judge_score': float("nan"),

    'week1_total_judge_score': 19,
    'week2_total_judge_score': 21,
    'week3_total_judge_score': 30,
    'week4_total_judge_score': 26,
    'week5_total_judge_score': 32,
    'week6_total_judge_score': 24,
    'week7_total_judge_score': float("nan"),
    'week8_total_judge_score': float("nan"),
    'week9_total_judge_score': float("nan"),
    'week10_total_judge_score': float("nan"),
    'week11_total_judge_score': float("nan"),

    'results': 'Eliminated Episode 6',
    'placement': 8,
    'Gender': 'Female',
    'Finalist': float("nan"),
    'FameScore': float("nan"),
    'Hotness Score': float("nan"),
    'dance experience': float("nan")
}

# Jenn Tran
df.loc[len(df)] = {
    'celebrity_name': 'Jenn Tran',
    'ballroom_partner': 'Sasha Farber',
    'celebrity_industry': 'TV Personality',
    'celebrity_homecountry': 'United States',
    'celebrity_age_during_season': 26,
    'season': 33,

    'week1_avg_judge_score': 7,
    'week2_avg_judge_score': 7,
    'week3_avg_judge_score': 8,
    'week4_avg_judge_score': 8,
    'week5_avg_judge_score': 8,
    'week6_avg_judge_score': 9,
    'week7_avg_judge_score': 10,
    'week8_avg_judge_score': float("nan"),
    'week9_avg_judge_score': float("nan"),
    'week10_avg_judge_score': float("nan"),
    'week11_avg_judge_score': float("nan"),

    'week1_total_judge_score': 19,
    'week2_total_judge_score': 19,
    'week3_total_judge_score': 31,
    'week4_total_judge_score': 31,
    'week5_total_judge_score': 32,
    'week6_total_judge_score': 27,
    'week7_total_judge_score': 28,
    'week8_total_judge_score': float("nan"),
    'week9_total_judge_score': float("nan"),
    'week10_total_judge_score': float("nan"),
    'week11_total_judge_score': float("nan"),

    'results': 'Eliminated Episode 7',
    'placement': 7,
    'Gender': 'Female',
    'Finalist': float("nan"),
    'FameScore': float("nan"),
    'Hotness Score': float("nan"),
    'dance experience': float("nan")
}

# Brooks Nader
df.loc[len(df)] = {
    'celebrity_name': 'Brooks Nader',
    'ballroom_partner': 'Gleb Savchenko',
    'celebrity_industry': 'Model',
    'celebrity_homecountry': 'United States',
    'celebrity_age_during_season': 27,
    'season': 33,

    'week1_avg_judge_score': 6,
    'week2_avg_judge_score': 7,
    'week3_avg_judge_score': 7,
    'week4_avg_judge_score': 9,
    'week5_avg_judge_score': 8,
    'week6_avg_judge_score': float("nan"),
    'week7_avg_judge_score': float("nan"),
    'week8_avg_judge_score': float("nan"),
    'week9_avg_judge_score': float("nan"),
    'week10_avg_judge_score': float("nan"),
    'week11_avg_judge_score': float("nan"),

    'week1_total_judge_score': 18,
    'week2_total_judge_score': 20,
    'week3_total_judge_score': 28,
    'week4_total_judge_score': 33,
    'week5_total_judge_score': 32,
    'week6_total_judge_score': float("nan"),
    'week7_total_judge_score': float("nan"),
    'week8_total_judge_score': float("nan"),
    'week9_total_judge_score': float("nan"),
    'week10_total_judge_score': float("nan"),
    'week11_total_judge_score': float("nan"),

    'results': 'Eliminated Episode 5',
    'placement': 9,
    'Gender': 'Female',
    'Finalist': float("nan"),
    'FameScore': float("nan"),
    'Hotness Score': float("nan"),
    'dance experience': float("nan")
}

# Reginald VelJohnson
df.loc[len(df)] = {
    'celebrity_name': 'Reginald VelJohnson',
    'ballroom_partner': 'Emma Slater',
    'celebrity_industry': 'Actor/Actress',
    'celebrity_homecountry': 'United States',
    'celebrity_age_during_season': 72,
    'season': 33,

    'week1_avg_judge_score': 6,
    'week2_avg_judge_score': 5,
    'week3_avg_judge_score': 6,
    'week4_avg_judge_score': 6,
    'week5_avg_judge_score': float("nan"),
    'week6_avg_judge_score': float("nan"),
    'week7_avg_judge_score': float("nan"),
    'week8_avg_judge_score': float("nan"),
    'week9_avg_judge_score': float("nan"),
    'week10_avg_judge_score': float("nan"),
    'week11_avg_judge_score': float("nan"),

    'week1_total_judge_score': 16,
    'week2_total_judge_score': 15,
    'week3_total_judge_score': 21,
    'week4_total_judge_score': 21,
    'week5_total_judge_score': float("nan"),
    'week6_total_judge_score': float("nan"),
    'week7_total_judge_score': float("nan"),
    'week8_total_judge_score': float("nan"),
    'week9_total_judge_score': float("nan"),
    'week10_total_judge_score': float("nan"),
    'week11_total_judge_score': float("nan"),

    'results': 'Eliminated Episode 4 (joint elimination)',
    'placement': 10,
    'Gender': 'Male',
    'Finalist': float("nan"),
    'FameScore': float("nan"),
    'Hotness Score': float("nan"),
    'dance experience': float("nan")
}

# Tori Spelling
df.loc[len(df)] = {
    'celebrity_name': 'Tori Spelling',
    'ballroom_partner': 'Pasha Pashkov',
    'celebrity_industry': 'Actor/Actress',
    'celebrity_homecountry': 'United States',
    'celebrity_age_during_season': 51,
    'season': 33,

    'week1_avg_judge_score': 6,
    'week2_avg_judge_score': 7,
    'week3_avg_judge_score': float("nan"),
    'week4_avg_judge_score': float("nan"),
    'week5_avg_judge_score': float("nan"),
    'week6_avg_judge_score': float("nan"),
    'week7_avg_judge_score': float("nan"),
    'week8_avg_judge_score': float("nan"),
    'week9_avg_judge_score': float("nan"),
    'week10_avg_judge_score': float("nan"),
    'week11_avg_judge_score': float("nan"),

    'week1_total_judge_score': 17,
    'week2_total_judge_score': 19,
    'week3_total_judge_score': float("nan"),
    'week4_total_judge_score': float("nan"),
    'week5_total_judge_score': float("nan"),
    'week6_total_judge_score': float("nan"),
    'week7_total_judge_score': float("nan"),
    'week8_total_judge_score': float("nan"),
    'week9_total_judge_score': float("nan"),
    'week10_total_judge_score': float("nan"),
    'week11_total_judge_score': float("nan"),

    'results': 'Eliminated Episode 2 (joint elimination)',
    'placement': 12,
    'Gender': 'Female',
    'Finalist': float("nan"),
    'FameScore': float("nan"),
    'Hotness Score': float("nan"),
    'dance experience': float("nan")
}

# Eric Roberts
df.loc[len(df)] = {
    'celebrity_name': 'Eric Roberts',
    'ballroom_partner': 'Britt Stewart',
    'celebrity_industry': 'Actor/Actress',
    'celebrity_homecountry': 'United States',
    'celebrity_age_during_season': 68,
    'season': 33,

    'week1_avg_judge_score': 5,
    'week2_avg_judge_score': 5,
    'week3_avg_judge_score': 6,
    'week4_avg_judge_score': 6,
    'week5_avg_judge_score': float("nan"),
    'week6_avg_judge_score': float("nan"),
    'week7_avg_judge_score': float("nan"),
    'week8_avg_judge_score': float("nan"),
    'week9_avg_judge_score': float("nan"),
    'week10_avg_judge_score': float("nan"),
    'week11_avg_judge_score': float("nan"),

    'week1_total_judge_score': 15,
    'week2_total_judge_score': 15,
    'week3_total_judge_score': 24,
    'week4_total_judge_score': 22,
    'week5_total_judge_score': float("nan"),
    'week6_total_judge_score': float("nan"),
    'week7_total_judge_score': float("nan"),
    'week8_total_judge_score': float("nan"),
    'week9_total_judge_score': float("nan"),
    'week10_total_judge_score': float("nan"),
    'week11_total_judge_score': float("nan"),

    'results': 'Eliminated Episode 4 (joint elimination)',
    'placement': 10,
    'Gender': 'Male',
    'Finalist': float("nan"),
    'FameScore': float("nan"),
    'Hotness Score': float("nan"),
    'dance experience': float("nan")
}

# Anna Delvey
df.loc[len(df)] = {
    'celebrity_name': 'Anna Delvey',
    'ballroom_partner': 'Ezra Sosa',
    'celebrity_industry': 'TV Personality',
    'celebrity_homecountry': 'Germany',
    'celebrity_age_during_season': 33,
    'season': 33,

    'week1_avg_judge_score': 6,
    'week2_avg_judge_score': 6,
    'week3_avg_judge_score': float("nan"),
    'week4_avg_judge_score': float("nan"),
    'week5_avg_judge_score': float("nan"),
    'week6_avg_judge_score': float("nan"),
    'week7_avg_judge_score': float("nan"),
    'week8_avg_judge_score': float("nan"),
    'week9_avg_judge_score': float("nan"),
    'week10_avg_judge_score': float("nan"),
    'week11_avg_judge_score': float("nan"),

    'week1_total_judge_score': 18,
    'week2_total_judge_score': 17,
    'week3_total_judge_score': float("nan"),
    'week4_total_judge_score': float("nan"),
    'week5_total_judge_score': float("nan"),
    'week6_total_judge_score': float("nan"),
    'week7_total_judge_score': float("nan"),
    'week8_total_judge_score': float("nan"),
    'week9_total_judge_score': float("nan"),
    'week10_total_judge_score': float("nan"),
    'week11_total_judge_score': float("nan"),

    'results': 'Eliminated Episode 2 (joint elimination)',
    'placement': 12,
    'Gender': 'Female',
    'Finalist': float("nan"),
    'FameScore': float("nan"),
    'Hotness Score': float("nan"),
    'dance experience': float("nan")
}

# SEASON 34 ######################################################

# Robert Irwin
df.loc[len(df)] = {
    'celebrity_name': 'Robert Irwin',
    'ballroom_partner': 'Witney Carson',
    'celebrity_industry': 'TV Personality',
    'celebrity_homecountry': 'Australia',
    'celebrity_age_during_season': 21,
    'season': 34,

    'week1_avg_judge_score': 8,
    'week2_avg_judge_score': 8,
    'week3_avg_judge_score': 8,
    'week4_avg_judge_score': 8,
    'week5_avg_judge_score': 9,
    'week6_avg_judge_score': 9,
    'week7_avg_judge_score': 10,
    'week8_avg_judge_score': 10,
    'week9_avg_judge_score': 10,
    'week10_avg_judge_score': 10,
    'week11_avg_judge_score': 10,

    'week1_total_judge_score': 15,
    'week2_total_judge_score': 22,
    'week3_total_judge_score': 22,
    'week4_total_judge_score': 22,
    'week5_total_judge_score': 35,
    'week6_total_judge_score': 36,
    'week7_total_judge_score': 38,
    'week8_total_judge_score': 38,
    'week9_total_judge_score': 40,
    'week10_total_judge_score': 30,
    'week11_total_judge_score': 30,

    'results': '1st Place',
    'placement': 1,
    'Gender': 'Male',
    'Finalist': float("nan"),
    'FameScore': float("nan"),
    'Hotness Score': float("nan"),
    'dance experience': float("nan")
}

# Alix Earle
df.loc[len(df)] = {
    'celebrity_name': 'Alix Earle',
    'ballroom_partner': 'Val Chmerkovskiy',
    'celebrity_industry': 'Social Media Personality',
    'celebrity_homecountry': 'United States',
    'celebrity_age_during_season': 24,
    'season': 34,

    'week1_avg_judge_score': 7,
    'week2_avg_judge_score': 7,
    'week3_avg_judge_score': 8,
    'week4_avg_judge_score': 8,
    'week5_avg_judge_score': 9,
    'week6_avg_judge_score': 9,
    'week7_avg_judge_score': 10,
    'week8_avg_judge_score': 10,
    'week9_avg_judge_score': 10,
    'week10_avg_judge_score': 10,
    'week11_avg_judge_score': 10,

    'week1_total_judge_score': 13,
    'week2_total_judge_score': 21,
    'week3_total_judge_score': 23,
    'week4_total_judge_score': 24,
    'week5_total_judge_score': 35,
    'week6_total_judge_score': 35,
    'week7_total_judge_score': 39,
    'week8_total_judge_score': 39,
    'week9_total_judge_score': 40,
    'week10_total_judge_score': 30,
    'week11_total_judge_score': 30,

    'results': '2nd Place',
    'placement': 2,
    'Gender': 'Female',
    'Finalist': float("nan"),
    'FameScore': float("nan"),
    'Hotness Score': float("nan"),
    'dance experience': float("nan")
}

# Jordan Chiles
df.loc[len(df)] = {
    'celebrity_name': 'Jordan Chiles',
    'ballroom_partner': 'Ezra Sosa',
    'celebrity_industry': 'Athlete',
    'celebrity_homecountry': 'United States',
    'celebrity_age_during_season': 24,
    'season': 34,

    'week1_avg_judge_score': 5,
    'week2_avg_judge_score': 8,
    'week3_avg_judge_score': 8,
    'week4_avg_judge_score': 8,
    'week5_avg_judge_score': 8,
    'week6_avg_judge_score': 10,
    'week7_avg_judge_score': 9,
    'week8_avg_judge_score': 10,
    'week9_avg_judge_score': 10,
    'week10_avg_judge_score': 10,
    'week11_avg_judge_score': 10,

    'week1_total_judge_score': 10,
    'week2_total_judge_score': 22,
    'week3_total_judge_score': 24,
    'week4_total_judge_score': 24,
    'week5_total_judge_score': 32,
    'week6_total_judge_score': 39,
    'week7_total_judge_score': 34,
    'week8_total_judge_score': 40,
    'week9_total_judge_score': 37,
    'week10_total_judge_score': 30,
    'week11_total_judge_score': 30,

    'results': '3rd Place',
    'placement': 3,
    'Gender': 'Female',
    'Finalist': float("nan"),
    'FameScore': float("nan"),
    'Hotness Score': float("nan"),
    'dance experience': float("nan")
}

# Dylan Efron
df.loc[len(df)] = {
    'celebrity_name': 'Dylan Efron',
    'ballroom_partner': 'Daniella Karagach',
    'celebrity_industry': 'TV Personality',
    'celebrity_homecountry': 'United States',
    'celebrity_age_during_season': 33,
    'season': 34,

    'week1_avg_judge_score': 5,
    'week2_avg_judge_score': 7,
    'week3_avg_judge_score': 8,
    'week4_avg_judge_score': 8,
    'week5_avg_judge_score': 9,
    'week6_avg_judge_score': 8,
    'week7_avg_judge_score': 9,
    'week8_avg_judge_score': 10,
    'week9_avg_judge_score': 10,
    'week10_avg_judge_score': 10,
    'week11_avg_judge_score': 10,

    'week1_total_judge_score': 10,
    'week2_total_judge_score': 20,
    'week3_total_judge_score': 23,
    'week4_total_judge_score': 23,
    'week5_total_judge_score': 36,
    'week6_total_judge_score': 32,
    'week7_total_judge_score': 35,
    'week8_total_judge_score': 40,
    'week9_total_judge_score': 40,
    'week10_total_judge_score': 28,
    'week11_total_judge_score': 30,

    'results': '4th Place',
    'placement': 4,
    'Gender': 'Male',
    'Finalist': float("nan"),
    'FameScore': float("nan"),
    'Hotness Score': float("nan"),
    'dance experience': float("nan")
}

# Elaine Hendrix
df.loc[len(df)] = {
    'celebrity_name': 'Elaine Hendrix',
    'ballroom_partner': 'Alan Bersten',
    'celebrity_industry': 'Actor/Actress',
    'celebrity_homecountry': 'United States',
    'celebrity_age_during_season': 54,
    'season': 34,

    'week1_avg_judge_score': 6,
    'week2_avg_judge_score': 7,
    'week3_avg_judge_score': 7,
    'week4_avg_judge_score': 8,
    'week5_avg_judge_score': 8,
    'week6_avg_judge_score': 9,
    'week7_avg_judge_score': 8,
    'week8_avg_judge_score': 10,
    'week9_avg_judge_score': 9,
    'week10_avg_judge_score': 10,
    'week11_avg_judge_score': 10,

    'week1_total_judge_score': 12,
    'week2_total_judge_score': 21,
    'week3_total_judge_score': 21,
    'week4_total_judge_score': 24,
    'week5_total_judge_score': 30,
    'week6_total_judge_score': 36,
    'week7_total_judge_score': 32,
    'week8_total_judge_score': 38,
    'week9_total_judge_score': 36,
    'week10_total_judge_score': 30,
    'week11_total_judge_score': 30,

    'results': '5th Place',
    'placement': 5,
    'Gender': 'Female',
    'Finalist': float("nan"),
    'FameScore': float("nan"),
    'Hotness Score': float("nan"),
    'dance experience': float("nan")
}

# Whitney Leavitt
df.loc[len(df)] = {
    'celebrity_name': 'Whitney Leavitt',
    'ballroom_partner': 'Mark Ballas',
    'celebrity_industry': 'TV Personality',
    'celebrity_homecountry': 'United States',
    'celebrity_age_during_season': 32,
    'season': 34,

    'week1_avg_judge_score': 8,
    'week2_avg_judge_score': 8,
    'week3_avg_judge_score': 8,
    'week4_avg_judge_score': 9,
    'week5_avg_judge_score': 9,
    'week6_avg_judge_score': 10,
    'week7_avg_judge_score': 10,
    'week8_avg_judge_score': 10,
    'week9_avg_judge_score': 10,
    'week10_avg_judge_score': 10,
    'week11_avg_judge_score': float("nan"),

    'week1_total_judge_score': 15,
    'week2_total_judge_score': 22,
    'week3_total_judge_score': 24,
    'week4_total_judge_score': 25,
    'week5_total_judge_score': 33,
    'week6_total_judge_score': 39,
    'week7_total_judge_score': 37,
    'week8_total_judge_score': 40,
    'week9_total_judge_score': 40,
    'week10_total_judge_score': 29,
    'week11_total_judge_score': float("nan"),

    'results': 'Eliminated Week 10',
    'placement': 6,
    'Gender': 'Female',
    'Finalist': float("nan"),
    'FameScore': float("nan"),
    'Hotness Score': float("nan"),
    'dance experience': float("nan")
}

# Andy Richter
df.loc[len(df)] = {
    'celebrity_name': 'Andy Richter',
    'ballroom_partner': 'Emma Slater',
    'celebrity_industry': 'Comedian',
    'celebrity_homecountry': 'United States',
    'celebrity_age_during_season': 58,
    'season': 34,

    'week1_avg_judge_score': 5,
    'week2_avg_judge_score': 6,
    'week3_avg_judge_score': 6,
    'week4_avg_judge_score': 6,
    'week5_avg_judge_score': 6,
    'week6_avg_judge_score': 7,
    'week7_avg_judge_score': 7,
    'week8_avg_judge_score': 10,
    'week9_avg_judge_score': 8,
    'week10_avg_judge_score': float("nan"),
    'week11_avg_judge_score': float("nan"),

    'week1_total_judge_score': 9,
    'week2_total_judge_score': 16,
    'week3_total_judge_score': 18,
    'week4_total_judge_score': 18,
    'week5_total_judge_score': 24,
    'week6_total_judge_score': 27,
    'week7_total_judge_score': 28,
    'week8_total_judge_score': 38,
    'week9_total_judge_score': 29,
    'week10_total_judge_score': float("nan"),
    'week11_total_judge_score': float("nan"),

    'results': 'Eliminated Week 9',
    'placement': 7,
    'Gender': 'Male',
    'Finalist': float("nan"),
    'FameScore': float("nan"),
    'Hotness Score': float("nan"),
    'dance experience': float("nan")
}

# Danielle Fishel
df.loc[len(df)] = {
    'celebrity_name': 'Danielle Fishel',
    'ballroom_partner': 'Pasha Pashkov',
    'celebrity_industry': 'Actor/Actress',
    'celebrity_homecountry': 'United States',
    'celebrity_age_during_season': 44,
    'season': 34,

    'week1_avg_judge_score': 6,
    'week2_avg_judge_score': 7,
    'week3_avg_judge_score': 7,
    'week4_avg_judge_score': 7,
    'week5_avg_judge_score': 8,
    'week6_avg_judge_score': 9,
    'week7_avg_judge_score': 9,
    'week8_avg_judge_score': 10,
    'week9_avg_judge_score': float("nan"),
    'week10_avg_judge_score': float("nan"),
    'week11_avg_judge_score': float("nan"),

    'week1_total_judge_score': 12,
    'week2_total_judge_score': 19,
    'week3_total_judge_score': 21,
    'week4_total_judge_score': 21,
    'week5_total_judge_score': 29,
    'week6_total_judge_score': 36,
    'week7_total_judge_score': 33,
    'week8_total_judge_score': 40,
    'week9_total_judge_score': float("nan"),
    'week10_total_judge_score': float("nan"),
    'week11_total_judge_score': float("nan"),

    'results': 'Eliminated Week 8',
    'placement': 8,
    'Gender': 'Female',
    'Finalist': float("nan"),
    'FameScore': float("nan"),
    'Hotness Score': float("nan"),
    'dance experience': float("nan")
}

# Jen Affleck
df.loc[len(df)] = {
    'celebrity_name': 'Jen Affleck',
    'ballroom_partner': 'Jan Ravnik',
    'celebrity_industry': 'TV Personality',
    'celebrity_homecountry': 'United States',
    'celebrity_age_during_season': 26,
    'season': 34,

    'week1_avg_judge_score': 6,
    'week2_avg_judge_score': 8,
    'week3_avg_judge_score': 7,
    'week4_avg_judge_score': 8,
    'week5_avg_judge_score': 8,
    'week6_avg_judge_score': 8,
    'week7_avg_judge_score': 8,
    'week8_avg_judge_score': float("nan"),
    'week9_avg_judge_score': float("nan"),
    'week10_avg_judge_score': float("nan"),
    'week11_avg_judge_score': float("nan"),

    'week1_total_judge_score': 12,
    'week2_total_judge_score': 22,
    'week3_total_judge_score': 19,
    'week4_total_judge_score': 23,
    'week5_total_judge_score': 29,
    'week6_total_judge_score': 32,
    'week7_total_judge_score': 32,
    'week8_total_judge_score': float("nan"),
    'week9_total_judge_score': float("nan"),
    'week10_total_judge_score': float("nan"),
    'week11_total_judge_score': float("nan"),

    'results': 'Eliminated Week 7',
    'placement': 9,
    'Gender': 'Female',
    'Finalist': float("nan"),
    'FameScore': float("nan"),
    'Hotness Score': float("nan"),
    'dance experience': float("nan")
}

# Scott Hoying
df.loc[len(df)] = {
    'celebrity_name': 'Scott Hoying',
    'ballroom_partner': 'Rylee Arnold',
    'celebrity_industry': 'Singer/Rapper',
    'celebrity_homecountry': 'United States',
    'celebrity_age_during_season': 33,
    'season': 34,

    'week1_avg_judge_score': 5,
    'week2_avg_judge_score': 6,
    'week3_avg_judge_score': 8,
    'week4_avg_judge_score': 7,
    'week5_avg_judge_score': 8,
    'week6_avg_judge_score': 7,
    'week7_avg_judge_score': float("nan"),
    'week8_avg_judge_score': float("nan"),
    'week9_avg_judge_score': float("nan"),
    'week10_avg_judge_score': float("nan"),
    'week11_avg_judge_score': float("nan"),

    'week1_total_judge_score': 10,
    'week2_total_judge_score': 18,
    'week3_total_judge_score': 22,
    'week4_total_judge_score': 21,
    'week5_total_judge_score': 30,
    'week6_total_judge_score': 28,
    'week7_total_judge_score': float("nan"),
    'week8_total_judge_score': float("nan"),
    'week9_total_judge_score': float("nan"),
    'week10_total_judge_score': float("nan"),
    'week11_total_judge_score': float("nan"),

    'results': 'Eliminated Week 6',
    'placement': 10,
    'Gender': 'Male',
    'Finalist': float("nan"),
    'FameScore': float("nan"),
    'Hotness Score': float("nan"),
    'dance experience': float("nan")
}

# Hilaria Baldwin
df.loc[len(df)] = {
    'celebrity_name': 'Hilaria Baldwin',
    'ballroom_partner': 'Gleb Savchenko',
    'celebrity_industry': 'Fitness Instructor',
    'celebrity_homecountry': 'United States',
    'celebrity_age_during_season': 41,
    'season': 34,

    'week1_avg_judge_score': 7,
    'week2_avg_judge_score': 7,
    'week3_avg_judge_score': 8,
    'week4_avg_judge_score': 8,
    'week5_avg_judge_score': float("nan"),
    'week6_avg_judge_score': float("nan"),
    'week7_avg_judge_score': float("nan"),
    'week8_avg_judge_score': float("nan"),
    'week9_avg_judge_score': float("nan"),
    'week10_avg_judge_score': float("nan"),
    'week11_avg_judge_score': float("nan"),

    'week1_total_judge_score': 14,
    'week2_total_judge_score': 21,
    'week3_total_judge_score': 22,
    'week4_total_judge_score': 23,
    'week5_total_judge_score': float("nan"),
    'week6_total_judge_score': float("nan"),
    'week7_total_judge_score': float("nan"),
    'week8_total_judge_score': float("nan"),
    'week9_total_judge_score': float("nan"),
    'week10_total_judge_score': float("nan"),
    'week11_total_judge_score': float("nan"),

    'results': 'Eliminated Week 4',
    'placement': 11,
    'Gender': 'Female',
    'Finalist': float("nan"),
    'FameScore': float("nan"),
    'Hotness Score': float("nan"),
    'dance experience': float("nan")
}

# Lauren Jauregui
df.loc[len(df)] = {
    'celebrity_name': 'Lauren Jauregui',
    'ballroom_partner': 'Brandon Armstrong',
    'celebrity_industry': 'Singer/Rapper',
    'celebrity_homecountry': 'United States',
    'celebrity_age_during_season': 29,
    'season': 34,

    'week1_avg_judge_score': 7,
    'week2_avg_judge_score': 7,
    'week3_avg_judge_score': 6,
    'week4_avg_judge_score': float("nan"),
    'week5_avg_judge_score': float("nan"),
    'week6_avg_judge_score': float("nan"),
    'week7_avg_judge_score': float("nan"),
    'week8_avg_judge_score': float("nan"),
    'week9_avg_judge_score': float("nan"),
    'week10_avg_judge_score': float("nan"),
    'week11_avg_judge_score': float("nan"),

    'week1_total_judge_score': 13,
    'week2_total_judge_score': 21,
    'week3_total_judge_score': 18,
    'week4_total_judge_score': float("nan"),
    'week5_total_judge_score': float("nan"),
    'week6_total_judge_score': float("nan"),
    'week7_total_judge_score': float("nan"),
    'week8_total_judge_score': float("nan"),
    'week9_total_judge_score': float("nan"),
    'week10_total_judge_score': float("nan"),
    'week11_total_judge_score': float("nan"),

    'results': 'Eliminated Week 3',
    'placement': 12,
    'Gender': 'Female',
    'Finalist': float("nan"),
    'FameScore': float("nan"),
    'Hotness Score': float("nan"),
    'dance experience': float("nan")
}

# Baron Davis
df.loc[len(df)] = {
    'celebrity_name': 'Baron Davis',
    'ballroom_partner': 'Britt Stewart',
    'celebrity_industry': 'Athlete',
    'celebrity_homecountry': 'United States',
    'celebrity_age_during_season': 46,
    'season': 34,

    'week1_avg_judge_score': 5,
    'week2_avg_judge_score': 6,
    'week3_avg_judge_score': float("nan"),
    'week4_avg_judge_score': float("nan"),
    'week5_avg_judge_score': float("nan"),
    'week6_avg_judge_score': float("nan"),
    'week7_avg_judge_score': float("nan"),
    'week8_avg_judge_score': float("nan"),
    'week9_avg_judge_score': float("nan"),
    'week10_avg_judge_score': float("nan"),
    'week11_avg_judge_score': float("nan"),

    'week1_total_judge_score': 10,
    'week2_total_judge_score': 18,
    'week3_total_judge_score': float("nan"),
    'week4_total_judge_score': float("nan"),
    'week5_total_judge_score': float("nan"),
    'week6_total_judge_score': float("nan"),
    'week7_total_judge_score': float("nan"),
    'week8_total_judge_score': float("nan"),
    'week9_total_judge_score': float("nan"),
    'week10_total_judge_score': float("nan"),
    'week11_total_judge_score': float("nan"),

    'results': 'Eliminated Week 2 (joint elimination)',
    'placement': 13,
    'Gender': 'Male',
    'Finalist': float("nan"),
    'FameScore': float("nan"),
    'Hotness Score': float("nan"),
    'dance experience': float("nan")
}

# Corey Feldman
df.loc[len(df)] = {
    'celebrity_name': 'Corey Feldman',
    'ballroom_partner': 'Jenna Johnson',
    'celebrity_industry': 'Actor/Actress',
    'celebrity_homecountry': 'United States',
    'celebrity_age_during_season': 54,
    'season': 34,

    'week1_avg_judge_score': 5,
    'week2_avg_judge_score': 5,
    'week3_avg_judge_score': float("nan"),
    'week4_avg_judge_score': float("nan"),
    'week5_avg_judge_score': float("nan"),
    'week6_avg_judge_score': float("nan"),
    'week7_avg_judge_score': float("nan"),
    'week8_avg_judge_score': float("nan"),
    'week9_avg_judge_score': float("nan"),
    'week10_avg_judge_score': float("nan"),
    'week11_avg_judge_score': float("nan"),

    'week1_total_judge_score': 9,
    'week2_total_judge_score': 15,
    'week3_total_judge_score': float("nan"),
    'week4_total_judge_score': float("nan"),
    'week5_total_judge_score': float("nan"),
    'week6_total_judge_score': float("nan"),
    'week7_total_judge_score': float("nan"),
    'week8_total_judge_score': float("nan"),
    'week9_total_judge_score': float("nan"),
    'week10_total_judge_score': float("nan"),
    'week11_total_judge_score': float("nan"),

    'results': 'Eliminated Week 2 (joint elimination)',
    'placement': 13,
    'Gender': 'Male',
    'Finalist': float("nan"),
    'FameScore': float("nan"),
    'Hotness Score': float("nan"),
    'dance experience': float("nan")
}

# Collect week score columns in numerical order
week_columns = sorted(
    [col for col in df.columns
     if col.startswith("week") and col.endswith("_avg_judge_score")],
    key=lambda col: int(col.split("_")[0].replace("week", ""))
)

# Convert N/A and zeros to NaN
df[week_columns] = (
    df[week_columns]
    .apply(pd.to_numeric, errors="coerce")
    .replace(0, float("nan"))
)

df["Finalist"] = False

for season in df["season"].unique():
    season_rows = df["season"] == season

    for column in reversed(week_columns):
        scores = df.loc[season_rows, column]

        if scores.gt(0).any():
            df.loc[season_rows, "Finalist"] = scores.gt(0)

            # Show which week was used and how many finalists it found
            print(
                f"Season {season}: {column}, "
                f"{scores.gt(0).sum()} finalists"
            )
            break

# print(df.head(10))
# print(df.loc[
#     df["celebrity_name"].str.strip().str.lower() == "jojo siwa",
#     ["celebrity_name", "Gender"]
# ])

# cleaning up the results column, making sure that everything is unified
df["results"] = (
    df["results"]
    .str.strip()
    .str.replace("Eliminated Episode", "Eliminated Week", regex=False)
    .str.replace(" (joint elimination)", "", regex=False))

# adding the dance experience column, I just got this information from google
dance_experience_list = [
    "Stacy Keibler",
    "Mario Lopez",
    "Sabrina Bryan",
    "Jane Seymour",
    "Kristi Yamaguchi",
    "Melissa Rycroft",
    "Mýa",
    "Nicole Scherzinger",
    "Jennifer Grey",
    "Zendaya",
    "Corbin Bleu",
    "Elizabeth Berkley",
    "Lea Thompson",
    "Heather Morris",
    "Normani",
    "Tinashe",
    "Alexis Ren",
    "Hannah Brown",
    "Kaitlyn Bristowe",
    "JoJo Siwa",
    "Amanda Kloots",
    "Melora Hardin",
    "Charli D'Amelio",
    "Heidi D'Amelio",
    "Ariana Madix",
    "Chandler Kinney",
    "Elaine Hendrix",
    "Hilaria Baldwin",
    "Whitney Leavitt"
]

df["dance_experience"] = df["celebrity_name"].isin(dance_experience_list).astype(int)
df = df.drop(columns = ["Hotness Score","dance experience "])

# dropping season 15
df = df[df['season'] != 15]

# changing gender and finalist to boolean
df['Finalist'] = df['Finalist'].astype(int)
df['Gender'] = (df['Gender'] == 'Male').astype(int)

#### NOT DONE YET ####################################################################################
# # Replace these example scores with your actual averages
# fame_scores = {
#     "Joey Graziadei": 25.5,
#     "Stephen Nedoroscik": 40.2,
#     "Trista Sutter": 18.3,
#     "Mario Lopez": 55.1
# }
### NOT DONE YET
# df["FameScore"] = pd.to_numeric(df["FameScore"], errors="coerce").astype(float)
# for name, score in fame_scores.items():
#     df.loc[df["celebrity_name"] == name, "FameScore"] = score
########################################################################################################

# saving the CSV making sure that all the columns get added properly and saved to the correct place
output_path = Path("/Users/kyleemcmullin/data5600/data5600-project2/project_code/DataCleaning/dancing_with_the_stars_cleaned.csv")

df.to_csv(output_path, index=False)

# Read the saved file to confirm the updates
saved_df = pd.read_csv(output_path)

# print("Saved to:", output_path.resolve())
# print(saved_df[["celebrity_name", "Gender", "Finalist", "dance_experience"]].head(10))
# print("Genders filled:", saved_df["Gender"].notna().sum())
print("all done")
