
import pandas as pd


# Calculate average BMI and blood glucose
def calculate_metrics(diabetes_df, non_diabetes_df):

    mean_bmi_diabetes = diabetes_df["bmi"].mean()
    mean_bmi_non = non_diabetes_df["bmi"].mean()

    mean_glucose_diabetes = diabetes_df["blood_glucose_level"].mean()
    mean_glucose_non = non_diabetes_df["blood_glucose_level"].mean()

    return (
        mean_bmi_diabetes,
        mean_bmi_non,
        mean_glucose_diabetes,
        mean_glucose_non
    )


# Calculate overall patient statistics
def patient_statistics(df):

    total_patients = len(df)

    diabetes_patients = len(df[df["diabetes"] == 1])
    non_diabetes_patients = len(df[df["diabetes"] == 0])

    diabetes_percentage = (diabetes_patients / total_patients) * 100
    non_diabetes_percentage = (non_diabetes_patients / total_patients) * 100

    return (
        total_patients,
        diabetes_patients,
        non_diabetes_patients,
        diabetes_percentage,
        non_diabetes_percentage
    )


# Calculate diabetes statistics for each category
def calculate_category_statistics(df, category_column):

    stats = df.groupby(
        category_column,
        observed=True
    ).agg(
        total_patients=("diabetes", "count"),
        diabetes_patients=("diabetes", "sum")
    ).reset_index()

    stats["diabetes_percentage"] = (
        stats["diabetes_patients"] / stats["total_patients"]
    ) * 100

    return stats


# Analyse diabetes by gender and age groups
def demographic_analysis(df):

    gender_stats = calculate_category_statistics(
        df, "gender"
    )

    age_df = df.copy()

    age_df["age_group"] = pd.cut(
        age_df["age"],
        bins=[0, 18, 30, 45, 60, 75, 81],
        labels=[
            "Under 18",
            "18-29",
            "30-44",
            "45-59",
            "60-74",
            "75-80"
        ],
        right=False
    )

    age_stats = calculate_category_statistics(
        age_df.dropna(subset=["age_group"]),
        "age_group"
    )

    return gender_stats, age_stats


# Analyse diabetes by hypertension and heart disease
def health_factor_analysis(df):

    health_df = df.copy()

    health_df["hypertension"] = health_df["hypertension"].map({
        0: "No",
        1: "Yes"
    })

    health_df["heart_disease"] = health_df["heart_disease"].map({
        0: "No",
        1: "Yes"
    })

    hypertension_stats = calculate_category_statistics(
        health_df, "hypertension"
    )

    heart_disease_stats = calculate_category_statistics(
        health_df, "heart_disease"
    )

    return hypertension_stats, heart_disease_stats


# Analyse diabetes by smoking history
def lifestyle_analysis(df):

    smoking_stats = calculate_category_statistics(
        df, "smoking_history"
    )

    return smoking_stats


# Analyse BMI, HbA1c and blood glucose
def clinical_measurement_analysis(df):

    measurements = {
        "BMI": "bmi",
        "HbA1c": "HbA1c_level",
        "Blood Glucose": "blood_glucose_level"
    }

    results = []

    for column_name, column in measurements.items():

        for status in [0, 1]:

            group = df[df["diabetes"] == status]

            diabetes_label = (
                "Diabetes" if status == 1
                else "Non-Diabetes"
            )

            results.append({
                "measurement": column_name,
                "diabetes_status": diabetes_label,
                "mean": group[column].mean(),
                "median": group[column].median(),
                "standard_deviation": group[column].std()
            })

    summary = pd.DataFrame(results)

    correlation_matrix = df[
        ["bmi", "HbA1c_level", "blood_glucose_level"]
    ].corr()

    return summary, correlation_matrix


# Analyse combinations of hypertension and heart disease
def combined_factor_analysis(df):

    combined_df = df.copy()

    # Convert binary values into readable labels
    combined_df["hypertension_status"] = (
        combined_df["hypertension"].map({
            0: "No",
            1: "Yes"
        })
    )

    combined_df["heart_disease_status"] = (
        combined_df["heart_disease"].map({
            0: "No",
            1: "Yes"
        })
    )

    # Combine both health conditions into one category
    combined_df["combined_health_status"] = (
        "Hypertension: "
        + combined_df["hypertension_status"]
        + " | Heart Disease: "
        + combined_df["heart_disease_status"]
    )

    # Calculate diabetes statistics for all four combinations
    combined_stats = calculate_category_statistics(
        combined_df,
        "combined_health_status"
    )

    return combined_stats
