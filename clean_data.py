import pandas as pd

# Load the sample Excel or CSV file
def load_data(file_path):
    if file_path.endswith(".csv"):
        df = pd.read_csv(file_path)
    else:
        df = pd.read_excel(file_path)
    return df

# Clean data: remove duplicates, fill missing values, strip spaces
def clean_data(df):
    df = df.drop_duplicates()
    df = df.fillna("")  # or use df.fillna(method="ffill") if preferred
    df.columns = df.columns.str.strip()  # remove extra spaces from headers
    return df

# Save cleaned data
def save_cleaned_data(df, output_path):
    df.to_excel(output_path, index=False)
    print(f"✅ Cleaned file saved to: {output_path}")

# Main runner
def main():
    file_path = "sample_data.xlsx"
    output_path = "cleaned_sample_data.xlsx"
    
    print("📂 Loading file...")
    df = load_data(file_path)

    print("Cleaning data...")
    cleaned_df = clean_data(df)

    print("Saving cleaned file...")
    save_cleaned_data(cleaned_df, output_path)

if __name__ == "__main__":
    main()
