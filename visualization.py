import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def dashboard(df):

    # --------------------------------------------------
    # 1. Dashboard theme and colour palette
    # --------------------------------------------------

    sns.set_theme(style="whitegrid")

    COLORS = {
        "blue": "#3498DB",
        "dark_blue": "#172B55",
        "coral": "#F0645A",
        "green": "#70C95B",
        "teal": "#22B58A",
        "purple": "#8060D0",
        "orange": "#FFA142",
        "yellow": "#F4D34F",
        "light_blue": "#EAF2FB",
        "border": "#B7CBE5"
    }

    # Diabetes group colours
    group_colors = {
        "Non-Diabetes": COLORS["blue"],
        "Diabetes": COLORS["coral"]
    }

    # Work on a copy of the original dataset
    plot_df = df.copy()

    plot_df["diabetes_label"] = plot_df["diabetes"].map({
        0: "Non-Diabetes",
        1: "Diabetes"
    })

    # Create a dashboard with 10 charts
    fig, axes = plt.subplots(
        5,
        2,
        figsize=(20, 30)
    )

    axes = axes.flatten()

    fig.suptitle(
        "DIABETES PROGRESSION METRICS DASHBOARD",
        fontsize=23,
        fontweight="bold",
        color=COLORS["dark_blue"],
        y=0.985
    )

    # --------------------------------------------------
    # Helper function for consistent chart styling
    # --------------------------------------------------

    def style_panel(ax, title):

        ax.set_title(
            title,
            fontsize=12,
            fontweight="bold",
            color=COLORS["dark_blue"],
            pad=14,
            bbox={
                "facecolor": COLORS["light_blue"],
                "edgecolor": COLORS["border"],
                "boxstyle": "round,pad=0.45",
                "linewidth": 1
            }
        )

        ax.set_facecolor("white")
        ax.set_axisbelow(True)

        ax.grid(
            True,
            axis="both",
            color="#DCE3ED",
            linewidth=0.7,
            alpha=0.8
        )

        for spine in ax.spines.values():
            spine.set_color(COLORS["border"])

    # --------------------------------------------------
    # Chart 1: Patient distribution
    # --------------------------------------------------

    labels = [
        "Non-Diabetes",
        "Diabetes"
    ]

    counts = (
        plot_df["diabetes_label"]
        .value_counts()
        .reindex(labels, fill_value=0)
    )

    bars = axes[0].bar(
        counts.index,
        counts.values,
        color=[
            group_colors[label] for label in counts.index
        ],
        width=0.65,
        edgecolor="white",
        linewidth=1.2
    )

    style_panel(axes[0], "Patient Distribution")

    axes[0].set_ylabel("Number of Patients")

    axes[0].set_ylim(
        0,
        counts.max() * 1.18
    )

    for bar in bars:

        axes[0].text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + counts.max() * 0.015,
            f"{int(bar.get_height()):,}",
            ha="center",
            fontweight="bold"
        )

    # --------------------------------------------------
    # Chart 2: Diabetes percentage by gender
    # --------------------------------------------------

    gender_stats = (
        plot_df.groupby(
            "gender",
            observed=True
        )["diabetes"].mean() * 100
    )

    gender_colors = {
        "Female": COLORS["purple"],
        "Male": COLORS["teal"],
        "Other": "#AAB3C0"
    }

    bars = axes[1].bar(
        gender_stats.index.astype(str),
        gender_stats.values,
        color=[
            gender_colors.get(gender, "#AAB3C0")
            for gender in gender_stats.index
        ],
        width=0.65,
        edgecolor="white",
        linewidth=1.2
    )

    style_panel(
        axes[1],
        "Diabetes Percentage by Gender"
    )

    axes[1].set_ylabel("Diabetes Percentage (%)")

    axes[1].set_ylim(
        0,
        max(gender_stats.max(), 1) * 1.25
    )

    for bar in bars:

        axes[1].text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.15,
            f"{bar.get_height():.1f}%",
            ha="center",
            fontweight="bold"
        )

    # --------------------------------------------------
    # Chart 3: Diabetes percentage by age group
    # --------------------------------------------------

    age_bins = [
        0, 18, 30, 45, 60, 75, 81
    ]

    age_labels = [
        "Under 18",
        "18-29",
        "30-44",
        "45-59",
        "60-74",
        "75-80"
    ]

    plot_df["age_group"] = pd.cut(
        plot_df["age"],
        bins=age_bins,
        labels=age_labels,
        right=False
    )

    age_stats = (
        plot_df.groupby(
            "age_group",
            observed=True
        )["diabetes"].mean() * 100
    )

    age_colors = [
        "#57B4E9",
        "#76C9E8",
        COLORS["green"],
        COLORS["yellow"],
        COLORS["orange"],
        COLORS["coral"]
    ]

    bars = axes[2].bar(
        age_stats.index.astype(str),
        age_stats.values,
        color=age_colors[:len(age_stats)],
        width=0.75,
        edgecolor="white",
        linewidth=1.2
    )

    style_panel(
        axes[2],
        "Diabetes Percentage by Age Group"
    )

    axes[2].set_ylabel("Diabetes Percentage (%)")
    axes[2].tick_params(axis="x", rotation=15)

    axes[2].set_ylim(
        0,
        age_stats.max() * 1.28
    )

    for bar in bars:

        axes[2].text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.2,
            f"{bar.get_height():.1f}%",
            ha="center",
            fontweight="bold",
            fontsize=9
        )

    # --------------------------------------------------
    # Chart 4: Diabetes by health condition
    # --------------------------------------------------

    hypertension_stats = (
        plot_df.groupby("hypertension")["diabetes"].mean()
        * 100
    )

    heart_stats = (
        plot_df.groupby("heart_disease")["diabetes"].mean()
        * 100
    )

    health_labels = [
        "No hypertension",
        "Hypertension",
        "No heart disease",
        "Heart disease"
    ]

    health_values = [
        hypertension_stats.get(0, 0),
        hypertension_stats.get(1, 0),
        heart_stats.get(0, 0),
        heart_stats.get(1, 0)
    ]

    health_colors = [
        COLORS["green"],
        COLORS["orange"],
        COLORS["blue"],
        COLORS["coral"]
    ]

    bars = axes[3].barh(
        health_labels,
        health_values,
        color=health_colors,
        edgecolor="white",
        linewidth=1.2
    )

    style_panel(
        axes[3],
        "Diabetes Percentage by Health Condition"
    )

    axes[3].set_xlabel("Diabetes Percentage (%)")

    axes[3].set_xlim(
        0,
        max(health_values) * 1.25
    )

    for bar in bars:

        axes[3].text(
            bar.get_width() + 0.3,
            bar.get_y() + bar.get_height() / 2,
            f"{bar.get_width():.1f}%",
            va="center",
            fontweight="bold",
            fontsize=9
        )

    # --------------------------------------------------
    # Chart 5: Diabetes by smoking history
    # --------------------------------------------------

    smoking_stats = (
        plot_df.groupby("smoking_history")["diabetes"].mean()
        * 100
    ).sort_values()

    smoking_colors = {
        "former": COLORS["coral"],
        "ever": COLORS["orange"],
        "not current": COLORS["yellow"],
        "current": COLORS["green"],
        "never": COLORS["blue"],
        "No Info": COLORS["purple"]
    }

    bars = axes[4].barh(
        smoking_stats.index.astype(str),
        smoking_stats.values,
        color=[
            smoking_colors.get(category, COLORS["blue"])
            for category in smoking_stats.index
        ],
        edgecolor="white",
        linewidth=1.2
    )

    style_panel(
        axes[4],
        "Diabetes Percentage by Smoking History"
    )

    axes[4].set_xlabel("Diabetes Percentage (%)")

    axes[4].set_xlim(
        0,
        smoking_stats.max() * 1.18
    )

    for bar in bars:

        axes[4].text(
            bar.get_width() + 0.1,
            bar.get_y() + bar.get_height() / 2,
            f"{bar.get_width():.1f}%",
            va="center",
            fontweight="bold",
            fontsize=9
        )

    # --------------------------------------------------
    # Chart 6: BMI distribution
    # --------------------------------------------------

    sns.boxplot(
        data=plot_df,
        x="diabetes_label",
        y="bmi",
        order=["Non-Diabetes", "Diabetes"],
        hue="diabetes_label",
        hue_order=["Non-Diabetes", "Diabetes"],
        palette=group_colors,
        dodge=False,
        legend=False,
        showfliers=False,
        linewidth=1.2,
        ax=axes[5]
    )

    style_panel(
        axes[5],
        "BMI Distribution by Diabetes Status"
    )

    axes[5].set_xlabel("")
    axes[5].set_ylabel("BMI")

    # --------------------------------------------------
    # Chart 7: HbA1c distribution
    # --------------------------------------------------

    sns.boxplot(
        data=plot_df,
        x="diabetes_label",
        y="HbA1c_level",
        order=["Non-Diabetes", "Diabetes"],
        hue="diabetes_label",
        hue_order=["Non-Diabetes", "Diabetes"],
        palette=group_colors,
        dodge=False,
        legend=False,
        showfliers=False,
        linewidth=1.2,
        ax=axes[6]
    )

    style_panel(
        axes[6],
        "HbA1c Distribution by Diabetes Status"
    )

    axes[6].set_xlabel("")
    axes[6].set_ylabel("HbA1c Level")

    # --------------------------------------------------
    # Chart 8: Blood glucose distribution
    # --------------------------------------------------

    sns.boxplot(
        data=plot_df,
        x="diabetes_label",
        y="blood_glucose_level",
        order=["Non-Diabetes", "Diabetes"],
        hue="diabetes_label",
        hue_order=["Non-Diabetes", "Diabetes"],
        palette=group_colors,
        dodge=False,
        legend=False,
        showfliers=False,
        linewidth=1.2,
        ax=axes[7]
    )

    style_panel(
        axes[7],
        "Blood Glucose Distribution by Diabetes Status"
    )

    axes[7].set_xlabel("")
    axes[7].set_ylabel("Blood Glucose Level")

    # --------------------------------------------------
    # Chart 9: Correlation heatmap
    # --------------------------------------------------

    numeric_columns = [
        "age",
        "hypertension",
        "heart_disease",
        "bmi",
        "HbA1c_level",
        "blood_glucose_level",
        "diabetes"
    ]

    correlation_matrix = plot_df[
        numeric_columns
    ].corr()

    # Shorten labels for readability
    correlation_matrix = correlation_matrix.rename(
        columns={
            "age": "Age",
            "hypertension": "Hypertension",
            "heart_disease": "Heart Disease",
            "bmi": "BMI",
            "HbA1c_level": "HbA1c",
            "blood_glucose_level": "Glucose",
            "diabetes": "Diabetes"
        },
        index={
            "age": "Age",
            "hypertension": "Hypertension",
            "heart_disease": "Heart Disease",
            "bmi": "BMI",
            "HbA1c_level": "HbA1c",
            "blood_glucose_level": "Glucose",
            "diabetes": "Diabetes"
        }
    )

    sns.heatmap(
        correlation_matrix,
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
        center=0,
        vmin=-1,
        vmax=1,
        linewidths=0.5,
        linecolor="white",
        cbar_kws={"shrink": 0.85},
        ax=axes[8]
    )

    style_panel(
        axes[8],
        "Correlation Heatmap"
    )

    axes[8].tick_params(
        axis="x",
        rotation=30,
        labelsize=8
    )

    axes[8].tick_params(
        axis="y",
        rotation=0,
        labelsize=8
    )

    # --------------------------------------------------
    # Chart 10: Combined health conditions
    # --------------------------------------------------

    plot_df["combined_condition"] = "Neither"

    plot_df.loc[
        (plot_df["hypertension"] == 1)
        & (plot_df["heart_disease"] == 0),
        "combined_condition"
    ] = "Hypertension only"

    plot_df.loc[
        (plot_df["hypertension"] == 0)
        & (plot_df["heart_disease"] == 1),
        "combined_condition"
    ] = "Heart disease only"

    plot_df.loc[
        (plot_df["hypertension"] == 1)
        & (plot_df["heart_disease"] == 1),
        "combined_condition"
    ] = "Both conditions"

    condition_order = [
        "Neither",
        "Hypertension only",
        "Heart disease only",
        "Both conditions"
    ]

    combined_stats = (
        plot_df.groupby("combined_condition")
        .agg(
            total_patients=("diabetes", "count"),
            diabetes_percentage=("diabetes", "mean")
        )
        .reindex(condition_order)
    )

    combined_stats["diabetes_percentage"] *= 100

    combined_colors = [
        COLORS["blue"],
        COLORS["green"],
        COLORS["orange"],
        COLORS["coral"]
    ]

    bars = axes[9].barh(
        combined_stats.index,
        combined_stats["diabetes_percentage"],
        color=combined_colors,
        edgecolor="white",
        linewidth=1.2
    )

    style_panel(
        axes[9],
        "Diabetes Percentage by Combined Health Conditions"
    )

    axes[9].set_xlabel("Diabetes Percentage (%)")

    axes[9].set_xlim(
        0,
        combined_stats["diabetes_percentage"].max() * 1.65
    )

    for i, bar in enumerate(bars):

        percentage = combined_stats[
            "diabetes_percentage"
        ].iloc[i]

        patients = combined_stats[
            "total_patients"
        ].iloc[i]

        axes[9].text(
            bar.get_width() + 0.3,
            bar.get_y() + bar.get_height() / 2,
            f"{percentage:.1f}% (n={patients:,})",
            va="center",
            fontweight="bold",
            fontsize=8
        )

    # --------------------------------------------------
    # Final dashboard layout
    # --------------------------------------------------

    fig.subplots_adjust(
        left=0.15,
        right=0.97,
        top=0.92,
        bottom=0.06,
        hspace=0.85,
        wspace=0.30
    )

    # Save dashboard as a high-resolution image
    plt.savefig(
        "diabetes_analysis_dashboard.png",
        dpi=300,
        bbox_inches="tight",
        facecolor="white"
    )

    print("\nDashboard saved as diabetes_analysis_dashboard.png")

    # Display dashboard
    plt.show()
