import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="FitLife Dashboard",
    page_icon="🏋️",
    layout="wide"
)

st.title("FitLife - Fitness Activity & Health Metrics Dashboard")

st.write("Fitness Activity and Health Analysis")


# Read the file
df = pd.read_csv(
    "FitLife_Fitness_Activity_Health_Metrics_January_to_December_2025.csv"
)

df["Date"] = pd.to_datetime(df["Date"])

# Creating month column
df["Month"] = df["Date"].dt.month_name()

months = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]


# Sidebar
st.sidebar.header("Filters")

month = st.sidebar.multiselect(
    "Select Month",
    months
)

activity = st.sidebar.multiselect(
    "Select Activity",
    df["Activity_Type"].unique()
)

fitness = st.sidebar.multiselect(
    "Select Fitness Level",
    df["Fitness_Level"].unique()
)

apply = st.sidebar.button("Apply Filters")

reset = st.sidebar.button("Reset")


if reset:
    st.rerun()


# Filtering
if apply:

    data = df.copy()

    if month:
        data = data[data["Month"].isin(month)]

    if activity:
        data = data[data["Activity_Type"].isin(activity)]

    if fitness:
        data = data[data["Fitness_Level"].isin(fitness)]

else:

    data = df.copy()


if len(data) == 0:

    st.warning("No data found for the selected filters.")

else:

    if apply:
        st.success(
            "Showing " + str(len(data)) + " records"
        )
    else:
        st.info("Showing complete 2025 data")


    # -------------------------------
    # SUMMARY
    # -------------------------------

    st.header("Fitness Summary")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Steps",
        f"{data['Steps'].sum():,.0f}"
    )

    c2.metric(
        "Calories Burned",
        f"{data['Calories_Burned'].sum():,.0f}"
    )

    c3.metric(
        "Average Exercise",
        f"{data['Exercise_Duration_Min'].mean():.1f} min"
    )

    c4.metric(
        "Average Sleep",
        f"{data['Sleep_Hours'].mean():.1f} hrs"
    )


    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Average Steps",
        f"{data['Steps'].mean():,.0f}"
    )

    c2.metric(
        "Average Heart Rate",
        f"{data['Heart_Rate'].mean():.0f} BPM"
    )

    c3.metric(
        "Average Weight",
        f"{data['Weight_KG'].mean():.1f} KG"
    )

    c4.metric(
        "Average BMI",
        f"{data['BMI'].mean():.1f}"
    )


    # -------------------------------
    # DATA
    # -------------------------------

    st.header("Fitness Data")

    st.dataframe(
        data,
        use_container_width=True
    )


    # -------------------------------
    # STEPS
    # -------------------------------

    st.header("Daily Steps")

    fig, ax = plt.subplots()

    ax.plot(
        data["Date"],
        data["Steps"],
        marker="o"
    )

    ax.set_xlabel("Date")
    ax.set_ylabel("Steps")

    plt.xticks(rotation=45)

    st.pyplot(fig)

    plt.close()


    # -------------------------------
    # CALORIES
    # -------------------------------

    st.header("Calories Burned")

    fig, ax = plt.subplots()

    ax.plot(
        data["Date"],
        data["Calories_Burned"],
        marker="o"
    )

    ax.set_xlabel("Date")
    ax.set_ylabel("Calories")

    plt.xticks(rotation=45)

    st.pyplot(fig)

    plt.close()


    # -------------------------------
    # ACTIVITY CHART
    # -------------------------------

    activity_count = data["Activity_Type"].value_counts()

    if len(activity_count) > 1:

        st.header("Activity Distribution")

        fig, ax = plt.subplots()

        ax.pie(
            activity_count,
            labels=activity_count.index,
            autopct="%1.1f%%"
        )

        st.pyplot(fig)

        plt.close()

    else:

        st.header("Activity Analysis")

        activity_name = activity_count.index[0]

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Activity",
            activity_name
        )

        c2.metric(
            "Workout Days",
            len(data)
        )

        c3.metric(
            "Average Duration",
            f"{data['Exercise_Duration_Min'].mean():.1f} min"
        )

        c4.metric(
            "Average Calories",
            f"{data['Calories_Burned'].mean():.0f}"
        )


    # -------------------------------
    # CALORIES BY ACTIVITY
    # -------------------------------

    if data["Activity_Type"].nunique() > 1:

        st.header("Average Calories by Activity")

        avg_calories = data.groupby(
            "Activity_Type"
        )["Calories_Burned"].mean()

        fig, ax = plt.subplots()

        ax.bar(
            avg_calories.index,
            avg_calories.values
        )

        ax.set_xlabel("Activity")
        ax.set_ylabel("Average Calories")

        plt.xticks(rotation=45)

        st.pyplot(fig)

        plt.close()


    # -------------------------------
    # EXERCISE AND CALORIES
    # -------------------------------

    st.header("Exercise Duration vs Calories")

    fig, ax = plt.subplots()

    ax.scatter(
        data["Exercise_Duration_Min"],
        data["Calories_Burned"]
    )

    ax.set_xlabel("Exercise Duration")
    ax.set_ylabel("Calories Burned")

    st.pyplot(fig)

    plt.close()


    # -------------------------------
    # STEPS HISTOGRAM
    # -------------------------------

    st.header("Steps Distribution")

    fig, ax = plt.subplots()

    ax.hist(
        data["Steps"],
        bins=15
    )

    ax.set_xlabel("Steps")
    ax.set_ylabel("Number of Days")

    st.pyplot(fig)

    plt.close()


    # -------------------------------
    # WEIGHT
    # -------------------------------

    st.header("Weight Trend")

    fig, ax = plt.subplots()

    ax.plot(
        data["Date"],
        data["Weight_KG"],
        marker="o"
    )

    ax.set_xlabel("Date")
    ax.set_ylabel("Weight (KG)")

    plt.xticks(rotation=45)

    st.pyplot(fig)

    plt.close()


    # -------------------------------
    # BMI
    # -------------------------------

    st.header("BMI Trend")

    fig, ax = plt.subplots()

    ax.plot(
        data["Date"],
        data["BMI"],
        marker="o"
    )

    ax.set_xlabel("Date")
    ax.set_ylabel("BMI")

    plt.xticks(rotation=45)

    st.pyplot(fig)

    plt.close()


    # -------------------------------
    # MONTHLY STEPS
    # -------------------------------

    if data["Month"].nunique() > 1:

        st.header("Monthly Steps")

        monthly_steps = data.groupby(
            "Month"
        )["Steps"].sum()

        monthly_steps = monthly_steps.reindex(
            [
                x for x in months
                if x in monthly_steps.index
            ]
        )

        fig, ax = plt.subplots()

        ax.bar(
            monthly_steps.index,
            monthly_steps.values
        )

        ax.set_xlabel("Month")
        ax.set_ylabel("Total Steps")

        plt.xticks(rotation=45)

        st.pyplot(fig)

        plt.close()


    # -------------------------------
    # SLEEP AND STEPS
    # -------------------------------

    st.header("Sleep vs Steps")

    fig, ax = plt.subplots()

    ax.scatter(
        data["Sleep_Hours"],
        data["Steps"]
    )

    ax.set_xlabel("Sleep Hours")
    ax.set_ylabel("Steps")

    st.pyplot(fig)

    plt.close()


    # -------------------------------
    # WATER
    # -------------------------------

    st.header("Water Intake")

    fig, ax = plt.subplots()

    ax.plot(
        data["Date"],
        data["Water_Intake_L"],
        marker="o"
    )

    ax.set_xlabel("Date")
    ax.set_ylabel("Water Intake (L)")

    plt.xticks(rotation=45)

    st.pyplot(fig)

    plt.close()


    # -------------------------------
    # STATISTICS
    # -------------------------------

    st.header("Summary Statistics")

    st.dataframe(
        data.describe(),
        use_container_width=True
    )