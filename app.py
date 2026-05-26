import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Data Visualization App", layout="wide")

st.title("📊 Data Visualization App")
st.write("Upload your dataset and explore visualizations easily!")

# ------------------- File Upload -------------------
uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.success("File uploaded successfully!")
    
    st.subheader("📁 Dataset Preview")
    st.dataframe(df.head())

    # ------------------- Summary -------------------
    st.subheader("📘 Dataset Summary")
    st.write(df.describe())

    # ------------------- Column Selection -------------------
    numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns.tolist()
    all_cols = df.columns.tolist()

    st.sidebar.header("Visualization Controls")

    # ------------------- Histogram -------------------
    st.subheader("📦 Histogram")
    col = st.sidebar.selectbox("Select a column for histogram", numeric_cols)

    fig, ax = plt.subplots()
    sns.histplot(df[col], kde=True, ax=ax)
    st.pyplot(fig)

    # ------------------- Line Chart -------------------
    st.subheader("📈 Line Chart")
    line_col = st.sidebar.selectbox("Select column for line chart", numeric_cols, key="line")

    st.line_chart(df[line_col])

    # ------------------- Bar Chart -------------------
    st.subheader("📊 Bar Chart")
    bar_x = st.sidebar.selectbox("X-axis (categorical)", all_cols, key="bar_x")
    bar_y = st.sidebar.selectbox("Y-axis (numeric)", numeric_cols, key="bar_y")

    if df[bar_x].nunique() < 50:
        plot_df = df.groupby(bar_x, as_index=False)[bar_y].mean()
        st.bar_chart(plot_df, x=bar_x, y=bar_y)

    else:
        st.warning("Too many categories to display bar chart")

    # ------------------- Scatter Plot -------------------
    st.subheader("🔵 Scatter Plot")
    x_col = st.sidebar.selectbox("X-axis", numeric_cols, key="xscatter")
    y_col = st.sidebar.selectbox("Y-axis", numeric_cols, key="yscatter")

    fig2, ax2 = plt.subplots()
    sns.scatterplot(x=df[x_col], y=df[y_col], ax=ax2)
    st.pyplot(fig2)

    # ------------------- Correlation Heatmap -------------------
    st.subheader("🔥 Correlation Heatmap")

    fig3, ax3 = plt.subplots(figsize=(10, 5))
    sns.heatmap(df[numeric_cols].corr(), annot=True, cmap="coolwarm", ax=ax3)
    st.pyplot(fig3)

else:
    st.info("Upload a CSV file to begin.")
