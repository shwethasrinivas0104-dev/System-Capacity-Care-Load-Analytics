import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Healthcare Care Load Analytics",
    layout="wide"
)

st.title("Healthcare Care Load Analytics")
st.caption(
    "Interactive analysis of CBP custody, HHS care load, "
    "transfers, and discharges."
)
st.write("Analysis of Unaccompanied Alien Children Program Data")

df = pd.read_csv("cleaned_healthcare_data.csv")

df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values("Date")
latest_care = df["Children in HHS Care"].iloc[-1]
st.metric("Latest Children in HHS Care", int(latest_care))
average_care = df["Children in HHS Care"].mean()
peak_care = df["Children in HHS Care"].max()

col1, col2 = st.columns(2)

col1.metric("Average HHS Care", int(average_care))
col2.metric("Peak HHS Care", int(peak_care))
st.subheader("HHS Care Load Trend")

chart_data = df.set_index("Date")["Children in HHS Care"]

st.line_chart(chart_data)
st.subheader("CBP vs HHS Care Comparison")

comparison = df.set_index("Date")[
    ["Children in CBP custody", "Children in HHS Care"]
]

st.line_chart(comparison)


st.subheader("Healthcare Dataset")
st.dataframe(df.head(10))
st.subheader("Data Summary")
st.write("Total Records:", len(df))
st.write("Start Date:", df["Date"].min().date())
st.write("End Date:", df["Date"].max().date())
st.write("Total Columns:", len(df.columns))

st.subheader("CBP Summary")

latest_cbp = df["Children in CBP custody"].iloc[-1]
average_cbp = df["Children in CBP custody"].mean()

st.write("Latest CBP Custody:", int(latest_cbp))
st.write("Average CBP Custody:", int(average_cbp))

st.subheader("HHS Discharge Summary")

latest_discharge = df["Children discharged from HHS Care"].iloc[-1]
average_discharge = df["Children discharged from HHS Care"].mean()

st.write("Latest HHS Discharges:", int(latest_discharge))
st.write("Average HHS Discharges:", int(average_discharge))

st.subheader("Children Transferred Out of CBP")

total_transferred = df["Children transferred out of CBP custody"].sum()

st.write("Total Children Transferred:", int(total_transferred))

st.subheader("Cumulative Net CBP Flow Summary")

total_apprehended = df["Children apprehended and placed in CBP custody*"].sum()
total_transferred = df["Children transferred out of CBP custody"].sum()

net_intake = total_apprehended - total_transferred

st.write( "Net CBP Flow:", int(net_intake))
st.write("Total Apprehended:", int(total_apprehended))
st.write("Total Transferred:", int(total_transferred))
st.subheader("Date Range Filter")

start_date = st.date_input("Start Date", df["Date"].min())
end_date = st.date_input("End Date", df["Date"].max())

filtered_df = df[
    (df["Date"] >= pd.Timestamp(start_date)) &
    (df["Date"] <= pd.Timestamp(end_date))
]
st.subheader("Filtered Healthcare Records")

st.write("Records Found:", len(filtered_df))
filtered_apprehended = filtered_df["Children apprehended and placed in CBP custody*"].sum()
filtered_transferred = filtered_df["Children transferred out of CBP custody"].sum()

filtered_net_flow = filtered_apprehended - filtered_transferred

st.write("Filtered Net CBP Flow:", int(filtered_net_flow))


st.dataframe(filtered_df)
st.subheader("Filtered HHS Care Trend")

st.line_chart(
    filtered_df.set_index("Date")["Children in HHS Care"]
)

st.subheader("Filtered HHS Care KPIs")

if not filtered_df.empty:
    col1, col2 = st.columns(2)

    col1.metric(
        "Average HHS Care",
        int(filtered_df["Children in HHS Care"].mean())
    )

    col2.metric(
        "Maximum HHS Care",
        int(filtered_df["Children in HHS Care"].max())
    )

    st.write(
        "Minimum HHS Care:",
        int(filtered_df["Children in HHS Care"].min())
    )

else:
    st.warning("No records found for the selected dates.")

st.subheader("Filtered CBP vs HHS Comparison")

comparison_filtered = filtered_df.set_index("Date")[
    ["Children in CBP custody", "Children in HHS Care"]
]

st.line_chart(comparison_filtered)

# Separate HHS Care Trend
st.subheader("HHS Care Load Trend")

st.line_chart(
    filtered_df.set_index("Date")["Children in HHS Care"]
)
# Separate CBP Custody Trend
st.subheader("CBP Custody Trend")

st.line_chart(
    filtered_df.set_index("Date")["Children in CBP custody"]
)
# Monthly Transfers and Discharges
st.subheader("Monthly Transfers and Discharges")

monthly_flows = filtered_df.set_index("Date").resample("MS")[
    ["Children transferred out of CBP custody",
     "Children discharged from HHS Care"]
].sum()

st.line_chart(monthly_flows)

# Download Filtered Data
st.subheader("Download Filtered Data")

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    "Download CSV Report",
    data=csv_data,
    file_name="filtered_healthcare_data.csv",
    mime="text/csv"
)
# Data Quality Summary
st.subheader("Data Quality Summary")

col1, col2 = st.columns(2)

col1.metric(
    "Missing Values",
    int(filtered_df.isnull().sum().sum())
)

col2.metric(
    "Duplicate Rows",
    int(filtered_df.duplicated().sum())
)



# Key Project Insight
st.subheader("Key Project Insight")

st.info(
    "HHS care levels changed significantly during the "
    "analysis period. Monitoring monthly care trends, "
    "transfers, and discharges helps understand changes "
    "in the overall care load."
)
# Latest Reporting Date
st.subheader("Latest Reporting Date")

st.write(
    "Latest available data:",
    filtered_df["Date"].max().strftime("%d %B %Y")
)
# Average CBP Custody
st.subheader("Average CBP Custody")

average_cbp = filtered_df["Children in CBP custody"].mean()

st.metric("Average CBP Custody", round(average_cbp, 2))

# Total Transfers
st.subheader("Total Transfers")

total_transfers = filtered_df[
    "Children transferred out of CBP custody"
].sum()

st.metric("Total Transfers", int(total_transfers))

# Total Discharges
st.subheader("Total Discharges")

total_discharges = filtered_df[
    "Children discharged from HHS Care"
].sum()

st.metric("Total Discharges", int(total_discharges))

# Average HHS Care
st.subheader("Average HHS Care")

average_hhs = filtered_df["Children in HHS Care"].mean()

st.metric("Average HHS Care", round(average_hhs, 2))

# Filtered Records Count
st.subheader("Filtered Records")

st.metric("Records in Selected Date Range", len(filtered_df))

# Project Conclusion
st.subheader("Project Conclusion")

st.write(
    "This dashboard provides insights into healthcare care "
    "load trends, CBP custody, transfers, and discharges "
    "using historical program data."
)


# Dashboard Footer
st.divider()
st.caption("Healthcare Care Load Analytics | Unaccompanied Children | 2026")

# Dataset Overview
st.divider()
st.subheader("Dataset Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Dataset Records", len(df))
    st.metric("Total Dataset Columns", len(df.columns))
    st.metric(
        "Average HHS Care",
        round(df["Children in HHS Care"].mean(), 2)
    )

with col2:
    st.metric(
        "Highest HHS Care",
        int(df["Children in HHS Care"].max())
    )
    st.metric(
        "Lowest HHS Care",
        int(df["Children in HHS Care"].min())
    )
    st.metric(
        "Average CBP Custody",
        round(df["Children in CBP custody"].mean(), 2)
    )

with col3:
    st.metric(
        "Highest CBP Custody",
        int(df["Children in CBP custody"].max())
    )
    st.metric(
        "Total HHS Discharges",
        int(df["Children discharged from HHS Care"].sum())
    )

st.write(
    "Dataset Coverage:",
    df["Date"].min().strftime("%d %B %Y"),
    "to",
    df["Date"].max().strftime("%d %B %Y")
)

st.success("Healthcare dataset loaded successfully and ready for analysis.")
