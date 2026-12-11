
import pandas as pd

# Columns expected in our diabetes dataset
REQUIRED_COLUMNS = [
    "gender",
    "age",
    "hypertension",
    "heart_disease",
    "smoking_history",
    "bmi",
    "HbA1c_level",
    "blood_glucose_level",
    "diabetes"
]


def clean_data():

    # Load the original dataset
    df = pd.read_csv("diabetes_prediction_dataset.csv")

    print("\nDATA CLEANING REPORT")
    print("-" * 35)

    print(f"Original number of rows: {len(df)}")

    # Check whether all required columns are present
    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Dataset is missing these columns: {missing_columns}"
        )

    # Check for missing values
    missing_values = df.isnull().sum().sum()
    missing_rows = df.isnull().any(axis=1).sum()

    print(f"Missing values found: {missing_values}")

    # Remove rows containing missing values, if any
    df = df.dropna()

    print(f"Rows removed due to missing values: {missing_rows}")

    # Check for and remove duplicate rows
    duplicate_rows = df.duplicated().sum()

    print(f"Duplicate rows found: {duplicate_rows}")

    df = df.drop_duplicates()

    print(f"Duplicate rows removed: {duplicate_rows}")
    print(f"Rows after cleaning: {len(df)}")

    # Save the cleaned dataset
    df.to_csv("cleaned_diabetes_dataset.csv", index=False)

    print("Cleaned dataset saved successfully!")

    return df
