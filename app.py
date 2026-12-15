import pandas as pd
import plotly.express as px
import streamlit as st


st.set_page_config(page_title="DSC 808 Sales Dashboard", layout="wide")
st.title("Interactive Sales Performance Dashboard")
st.caption("Filter by region and product category to explore revenue trends.")


@st.cache_data
def load_data() -> pd.DataFrame:
    data = {
        "Region": [
            "North America",
            "Europe",
            "Asia",
            "Africa",
            "North America",
            "Europe",
            "Asia",
            "Africa",
        ],
        "Product_Category": [
            "Electronics",
            "Books",
            "Beauty",
            "Home",
            "Beauty",
            "Electronics",
            "Home",
            "Books",
        ],
        "Total_Revenue": [
            14500.0,
            6200.0,
            8900.0,
            5400.0,
            7800.0,
            16200.0,
            9300.0,
            4800.0,
        ],
        "Units_Sold": [120, 310, 240, 150, 190, 145, 210, 260],
    }
    return pd.DataFrame(data)


def format_kes(amount: float) -> str:
    return f"KES {amount:,.2f}"


df = load_data()

st.sidebar.header("Filter Data")
selected_regions = st.sidebar.multiselect(
    "Select Region(s)",
    options=sorted(df["Region"].unique()),
    default=sorted(df["Region"].unique()),
)

selected_categories = st.sidebar.multiselect(
    "Select Product Category(ies)",
    options=sorted(df["Product_Category"].unique()),
    default=sorted(df["Product_Category"].unique()),
)

if not selected_regions or not selected_categories:
    st.warning("Please select at least one region and one product category.")
    st.stop()

filtered_df = df[
    df["Region"].isin(selected_regions)
    & df["Product_Category"].isin(selected_categories)
]

col1, col2, col3 = st.columns(3)
col1.metric("Total Revenue", format_kes(filtered_df["Total_Revenue"].sum()))
col2.metric("Average Revenue", format_kes(filtered_df["Total_Revenue"].mean()))
col3.metric("Total Units Sold", f"{filtered_df['Units_Sold'].sum():,}")

tab1, tab2 = st.tabs(["Revenue by Product", "Revenue by Region"])

with tab1:
    prod_df = (
        filtered_df.groupby("Product_Category", as_index=False)["Total_Revenue"]
        .sum()
        .sort_values("Total_Revenue", ascending=False)
    )

    fig_prod = px.bar(
        prod_df,
        x="Product_Category",
        y="Total_Revenue",
        color="Product_Category",
        title="Total Revenue by Product Category",
    )

    fig_prod.update_traces(
        texttemplate="KES %{y:,.0f}",
        textposition="outside",
        hovertemplate="<b>%{x}</b><br>Total Revenue: KES %{y:,.2f}<extra></extra>",
    )

    fig_prod.update_yaxes(tickprefix="KES ", tickformat=",")
    st.plotly_chart(fig_prod, use_container_width=True)

with tab2:
    reg_df = filtered_df.groupby("Region", as_index=False)["Total_Revenue"].sum()

    fig_reg = px.pie(
        reg_df,
        names="Region",
        values="Total_Revenue",
        title="Revenue Share by Region",
    )

    fig_reg.update_traces(
        hovertemplate=(
            "<b>%{label}</b><br>Total Revenue: KES %{value:,.2f}"
            "<br>Share: %{percent}<extra></extra>"
        )
    )

    st.plotly_chart(fig_reg, use_container_width=True)

with st.expander("View Filtered Data"):
    st.dataframe(filtered_df, use_container_width=True)
