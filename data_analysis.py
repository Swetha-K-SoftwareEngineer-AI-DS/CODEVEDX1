import pandas as pd

# Read the dataset
df = pd.read_csv("titanic.csv")

# Display first 5 rows
print(df.head())
import pandas as pd
# Read the dataset
df = pd.read_csv("titanic.csv")

# Display first 5 rows
print(df.head())

# Display information about the dataset
print(df.info())
import pandas as pd

# Read the dataset
df = pd.read_csv("titanic.csv")

# Display first 5 rows
print(df.head())

# Display information about the dataset
print(df.info())
# Find missing values
print(df.isnull().sum())
# Remove rows with missing values
df = df.dropna()

# Display the new shape
print(df.shape)
# Statistical summary
print(df.describe())# Count male and female passengers
print(df['Sex'].value_counts())
# Find average age
print(df['Age'].mean())
# Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

print("Cleaned dataset saved successfully!")