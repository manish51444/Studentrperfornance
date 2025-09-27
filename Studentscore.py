import numpy as np
import pandas as pd

# Create a sample dataset of student exam scores
np.random.seed(42)  # For reproducible results
data = {
    'StudentID': range(1, 11),
    'Math': np.random.randint(50, 100, 10),
    'Science': np.random.randint(50, 100, 10),
    'English': np.random.randint(50, 100, 10)
}

# Create DataFrame
df = pd.DataFrame(data)
print("Original Dataset:")
print(df)

# Calculate average score for each student
df['Average'] = df[['Math', 'Science', 'English']].mean(axis=1).round(2)

# Determine pass/fail status (passing grade >= 60)
df['Status'] = np.where(df['Average'] >= 60, 'Pass', 'Fail')

# Calculate class statistics using NumPy
math_scores = df['Math'].values
science_scores = df['Science'].values
english_scores = df['English'].values

stats = {
    'Subject': ['Math', 'Science', 'English'],
    'Mean': [np.mean(math_scores).round(2), 
             np.mean(science_scores).round(2), 
             np.mean(english_scores).round(2)],
    'Median': [np.median(math_scores), 
               np.median(science_scores), 
               np.median(english_scores)],
    'Std_Dev': [np.std(math_scores).round(2), 
                np.std(science_scores).round(2), 
                np.std(english_scores).round(2)]
}

# Create statistics summary
stats_df = pd.DataFrame(stats)
print("\nSubject Statistics:")
print(stats_df)

# Display final results
print("\nFinal Student Report:")
print(df)
print(f"\nOverall Pass Rate: {(df['Status'].value_counts()['Pass']/len(df))*100}%")