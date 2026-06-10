import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv('tested.csv')

# Check missing values
print(df.isnull().sum())

# Fill missing Age values
df['Age'] = df['Age'].fillna(df['Age'].median())

# Fill missing Fare values
df['Fare'] = df['Fare'].fillna(df['Fare'].median())

# Remove duplicates
df = df.drop_duplicates()

# Save cleaned dataset
df.to_csv('cleaned_tested.csv', index=False)

# Visualization 1: Survival Count
df['Survived'].value_counts().plot(kind='bar')
plt.title('Survival Count')
plt.show()

# Visualization 2: Passenger Class Distribution
df['Pclass'].value_counts().plot(kind='bar')
plt.title('Passenger Class Distribution')
plt.show()

# Visualization 3: Age Distribution
df['Age'].plot(kind='hist', bins=20)
plt.title('Age Distribution')
plt.show()
print("Project Completed Successfully!")