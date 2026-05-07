# Importing necessary libraries
import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Set the title and subtitle of the app
st.title("Data Visualization App")
st.subheader("Data Analysis using Python & Streamlit")

# 2. Upload Dataset
upload = st.file_uploader("Upload your CSV file", type=["csv"])

if upload is not None:

    # Read CSV file
    df = pd.read_csv(upload)

    # 3. Show Dataset Preview
    if st.checkbox("Preview Dataset"):

        if st.button("Head"):
            st.write(df.head())

        if st.button("Tail"):
            st.write(df.tail())

    # 4. Check Datatype of Each Column
    if st.checkbox("Check Datatypes"):
        st.write(df.dtypes)

    # 5. Find Shape of Dataset
    if st.checkbox("Shape of Dataset"):
        st.write("Number of Rows:", df.shape[0])
        st.write("Number of Columns:", df.shape[1])

    # 6. Find Null Values in Dataset
    if st.checkbox("Check Null Values"):

        test = df.isnull().sum().any()

        if test == True:
            st.warning("Null Values Found in the Dataset")

            plt.figure(figsize=(10, 5))
            sns.heatmap(df.isnull())
            st.pyplot(plt)

        else:
            st.success("No Null Values Found in the Dataset")

    # 7. Find Duplicate Values in Dataset
    if st.checkbox("Check Duplicate Values"):

        test = df.duplicated().sum().any()

        if test == True:

            st.warning("Duplicate Values Found in the Dataset")

            dup = st.selectbox(
                "Select Action for Duplicates",
                ("Show Duplicates", "Remove Duplicates")
            )

            if dup == "Show Duplicates":
                st.write(df[df.duplicated()])

            if dup == "Remove Duplicates":
                df = df.drop_duplicates()
                st.success("Duplicates Removed Successfully")

        else:
            st.success("No Duplicate Values Found in the Dataset")

    # 8. Show Summary of Dataset
    if st.checkbox("Summary of Dataset"):
        st.write(df.describe())

    # 9. Show Correlation Between Columns
    if st.checkbox("Correlation Between Columns"):
        st.write(df.corr(numeric_only=True))

    # 10. About Section
    if st.button("About App"):

        st.info(
            "This app is developed by Saloni Patidar. "
            "It allows users to upload a CSV file and perform "
            "basic data analysis and visualization using "
            "Streamlit, Pandas, Seaborn, and Matplotlib."
        )

    # 11. Developer Section
    if st.button("By Developer"):

        st.info(
            "Saloni Patidar is a data enthusiast and developer "
            "who created this app to help users easily analyze "
            "and visualize their datasets. With a passion for "
            "data science and programming, Saloni aims to make "
            "data analysis accessible to everyone through "
            "user-friendly applications like this one."
        )

    # 12. Download Updated Dataset
    if st.button("Download Updated Dataset"):

        df.to_csv("updated_dataset.csv", index=False)

        st.success(
            "Updated dataset downloaded successfully as "
            "'updated_dataset.csv' in the same location "
            "where the app is running."
        )

# Deployment command for Heroku:
# web: sh setup.sh && streamlit run main.py
