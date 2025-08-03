import streamlit as st
import pandas as pd
import io

st.set_page_config(page_title="AI Data Cleaner", layout="wide")

st.title("🧼 AI-Powered Data Cleaning Agent")

# Step 1: File upload
uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.subheader("📊 Preview of Uploaded Data")
    st.dataframe(df.head())

    st.subheader("📌 Dataset Info")
    st.write(f"🧾 Rows: {df.shape[0]}, Columns: {df.shape[1]}")
    st.write(df.dtypes)

    st.subheader("🤖 AI Cleaning Suggestions")

    issues = []
    if df.isnull().sum().sum() > 0:
        issues.append("🔸 Missing values detected")

    if df.duplicated().sum() > 0:
        issues.append("🔸 Duplicate rows detected")

    object_cols = df.select_dtypes(include='object')
    try_numeric = object_cols.apply(pd.to_numeric, errors='coerce')
    if try_numeric.isnull().sum().sum() > 0:
        issues.append("🔸 Non-numeric values in numeric-looking columns")

    if not issues:
        st.success("✅ No major issues found! Your data looks clean.")
    else:
        for issue in issues:
            st.warning(issue)

        st.subheader("🛠️ Apply Fixes")

        if st.checkbox("Remove duplicate rows"):
            df = df.drop_duplicates()
            st.success("✔ Duplicates removed")

        if st.checkbox("Fill missing values (with 0 or 'Missing')"):
            df = df.fillna(0).replace('', 'Missing')
            st.success("✔ Missing values handled")

        st.subheader("✅ Cleaned Data Preview")
        st.dataframe(df.head())

        st.subheader("⬇️ Download Cleaned CSV")
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button("Download CSV", csv, file_name="cleaned_data.csv", mime="text/csv")
