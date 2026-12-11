
from cleaning import clean_data

from analysis import (
    calculate_metrics,
    patient_statistics,
    demographic_analysis,
    health_factor_analysis,
    lifestyle_analysis,
    clinical_measurement_analysis,
    combined_factor_analysis
)

from visualization import dashboard


# Project heading
print("=" * 60)
print("        DIABETES PROGRESSION METRICS PROJECT")
print("=" * 60)


# Step 1: Load and clean the dataset
df = clean_data()


# Step 2: Separate diabetes and non-diabetes patients
diabetes_df = df[df["diabetes"] == 1]
non_diabetes_df = df[df["diabetes"] == 0]


# Step 3: Overall patient statistics
(
    total_patients,
    diabetes_patients,
    non_diabetes_patients,
    diabetes_percentage,
    non_diabetes_percentage
) = patient_statistics(df)


print("\nPATIENT STATISTICS")
print("-" * 40)

print(f"Total Patients          : {total_patients}")
print(f"Diabetes Patients       : {diabetes_patients}")
print(f"Non-Diabetes Patients   : {non_diabetes_patients}")
print(f"Diabetes Percentage     : {diabetes_percentage:.2f}%")
print(f"Non-Diabetes Percentage : {non_diabetes_percentage:.2f}%")


# Step 4: Demographic analysis
gender_stats, age_stats = demographic_analysis(df)


print("\nDIABETES ANALYSIS BY GENDER")
print("-" * 50)

print(gender_stats.to_string(
    index=False,
    formatters={
        "diabetes_percentage": "{:.2f}%".format
    }
))


print("\nDIABETES ANALYSIS BY AGE GROUP")
print("-" * 50)

print(age_stats.to_string(
    index=False,
    formatters={
        "diabetes_percentage": "{:.2f}%".format
    }
))


# Step 5: Health condition analysis
hypertension_stats, heart_disease_stats = health_factor_analysis(df)


print("\nDIABETES ANALYSIS BY HYPERTENSION")
print("-" * 50)

print(hypertension_stats.to_string(
    index=False,
    formatters={
        "diabetes_percentage": "{:.2f}%".format
    }
))


print("\nDIABETES ANALYSIS BY HEART DISEASE")
print("-" * 50)

print(heart_disease_stats.to_string(
    index=False,
    formatters={
        "diabetes_percentage": "{:.2f}%".format
    }
))


# Step 6: Lifestyle analysis
smoking_stats = lifestyle_analysis(df)


print("\nDIABETES ANALYSIS BY SMOKING HISTORY")
print("-" * 50)

print(smoking_stats.to_string(
    index=False,
    formatters={
        "diabetes_percentage": "{:.2f}%".format
    }
))


# Step 7: Clinical measurement analysis
clinical_stats, correlation_matrix = (
    clinical_measurement_analysis(df)
)


print("\nCLINICAL MEASUREMENT ANALYSIS")
print("-" * 60)

print(clinical_stats.to_string(
    index=False,
    formatters={
        "mean": "{:.2f}".format,
        "median": "{:.2f}".format,
        "standard_deviation": "{:.2f}".format
    }
))


print("\nCORRELATION BETWEEN CLINICAL MEASUREMENTS")
print("-" * 60)

print(correlation_matrix.round(3).to_string())


# Step 8: Combined health condition analysis
combined_stats = combined_factor_analysis(df)


print("\nDIABETES ANALYSIS BY COMBINED HEALTH CONDITIONS")
print("-" * 65)

print(combined_stats.to_string(
    index=False,
    formatters={
        "diabetes_percentage": "{:.2f}%".format
    }
))


# Step 9: Calculate averages for dashboard
(
    mean_bmi_diabetes,
    mean_bmi_non,
    mean_glucose_diabetes,
    mean_glucose_non
) = calculate_metrics(diabetes_df, non_diabetes_df)


print("\nAVERAGE BMI")
print("-" * 40)

print(f"Diabetes Patients     : {mean_bmi_diabetes:.2f}")
print(f"Non-Diabetes Patients : {mean_bmi_non:.2f}")


print("\nAVERAGE BLOOD GLUCOSE LEVEL")
print("-" * 40)

print(f"Diabetes Patients     : {mean_glucose_diabetes:.2f}")
print(f"Non-Diabetes Patients : {mean_glucose_non:.2f}")


# Step 10: Display dashboard
dashboard(df)


# Step 11: Project conclusion
print("\n" + "=" * 60)
print("CONCLUSION")
print("=" * 60)

print("1. The dataset contains diabetes and non-diabetes patients.")
print("2. Average BMI differs between the two diabetes groups.")
print("3. Average blood glucose differs between the two groups.")
print("4. Diabetes percentages vary across demographic groups.")
print("5. Health conditions and smoking history can be compared.")
print("6. Clinical measurements can be examined using correlations.")
print("7. Combined health conditions can also be compared.")

print("\nProject Completed Successfully!")
