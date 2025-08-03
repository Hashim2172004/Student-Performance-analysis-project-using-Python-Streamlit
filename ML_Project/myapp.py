import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set page config
st.set_page_config(page_title="Student Performance Analysis", layout="wide")

# Load data
@st.cache_data
def load_data():
    data = pd.read_csv("StudentsPerformance.csv")
    return data

df = load_data()

# Sidebar filters
st.sidebar.header("Filter Data")
gender_filter = st.sidebar.multiselect(
    "Gender", 
    options=df['gender'].unique(), 
    default=df['gender'].unique()
)

ethnicity_filter = st.sidebar.multiselect(
    "Race/Ethnicity", 
    options=df['race/ethnicity'].unique(), 
    default=df['race/ethnicity'].unique()
)

parent_education_filter = st.sidebar.multiselect(
    "Parental Education", 
    options=df['parental level of education'].unique(), 
    default=df['parental level of education'].unique()
)

lunch_filter = st.sidebar.multiselect(
    "Lunch Type", 
    options=df['lunch'].unique(), 
    default=df['lunch'].unique()
)

test_prep_filter = st.sidebar.multiselect(
    "Test Preparation", 
    options=df['test preparation course'].unique(), 
    default=df['test preparation course'].unique()
)

# Apply filters
filtered_df = df[
    (df['gender'].isin(gender_filter)) &
    (df['race/ethnicity'].isin(ethnicity_filter)) &
    (df['parental level of education'].isin(parent_education_filter)) &
    (df['lunch'].isin(lunch_filter)) &
    (df['test preparation course'].isin(test_prep_filter))
]

# Main content
st.title("Student Performance Analysis Dashboard")

# Display filtered data
st.subheader("Filtered Data")
st.dataframe(filtered_df)

# Key metrics
st.subheader("Key Metrics")
col1, col2, col3 = st.columns(3)
col1.metric("Total Students", len(filtered_df))
col2.metric("Average Math Score", round(filtered_df['math score'].mean(), 1))
col3.metric("Average Reading Score", round(filtered_df['reading score'].mean(), 1))

col4, col5, col6 = st.columns(3)
col4.metric("Average Writing Score", round(filtered_df['writing score'].mean(), 1))
col5.metric("Completed Test Prep", 
            len(filtered_df[filtered_df['test preparation course'] == 'completed']))
col6.metric("Standard Lunch", 
            len(filtered_df[filtered_df['lunch'] == 'standard']))

# Visualization tabs
tab1, tab2, tab3, tab4 = st.tabs(["Score Distributions", "Demographics", "Performance by Factors", "Correlations"])

with tab1:
    st.subheader("Score Distributions")
    
    fig, axes = plt.subplots(1, 3, figsize=(18, 5))
    
    sns.histplot(filtered_df['math score'], kde=True, ax=axes[0])
    axes[0].set_title("Math Score Distribution")
    
    sns.histplot(filtered_df['reading score'], kde=True, ax=axes[1])
    axes[1].set_title("Reading Score Distribution")
    
    sns.histplot(filtered_df['writing score'], kde=True, ax=axes[2])
    axes[2].set_title("Writing Score Distribution")
    
    st.pyplot(fig)

with tab2:
    st.subheader("Demographic Breakdown")
    
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    
    sns.countplot(data=filtered_df, x='gender', ax=axes[0, 0])
    axes[0, 0].set_title("Gender Distribution")
    
    sns.countplot(data=filtered_df, x='race/ethnicity', ax=axes[0, 1])
    axes[0, 1].set_title("Race/Ethnicity Distribution")
    axes[0, 1].tick_params(axis='x', rotation=45)
    
    sns.countplot(data=filtered_df, x='parental level of education', ax=axes[1, 0])
    axes[1, 0].set_title("Parental Education Level")
    axes[1, 0].tick_params(axis='x', rotation=45)
    
    sns.countplot(data=filtered_df, x='lunch', ax=axes[1, 1])
    axes[1, 1].set_title("Lunch Type Distribution")
    
    plt.tight_layout()
    st.pyplot(fig)

with tab3:
    st.subheader("Performance by Demographic Factors")
    
    factor = st.selectbox(
        "Select factor to analyze:",
        options=['gender', 'race/ethnicity', 'parental level of education', 'lunch', 'test preparation course']
    )
    
    fig, axes = plt.subplots(1, 3, figsize=(18, 5))
    
    sns.boxplot(data=filtered_df, x=factor, y='math score', ax=axes[0])
    axes[0].set_title(f"Math Score by {factor}")
    axes[0].tick_params(axis='x', rotation=45)
    
    sns.boxplot(data=filtered_df, x=factor, y='reading score', ax=axes[1])
    axes[1].set_title(f"Reading Score by {factor}")
    axes[1].tick_params(axis='x', rotation=45)
    
    sns.boxplot(data=filtered_df, x=factor, y='writing score', ax=axes[2])
    axes[2].set_title(f"Writing Score by {factor}")
    axes[2].tick_params(axis='x', rotation=45)
    
    st.pyplot(fig)

with tab4:
    st.subheader("Correlation Analysis")
    
    # Calculate average score
    filtered_df['average score'] = filtered_df[['math score', 'reading score', 'writing score']].mean(axis=1)
    
    # Numeric columns for correlation
    numeric_cols = ['math score', 'reading score', 'writing score', 'average score']
    
    # Plot correlation heatmap
    corr = filtered_df[numeric_cols].corr()
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(corr, annot=True, cmap='coolwarm', ax=ax)
    st.pyplot(fig)
    
    # Scatter plots
    st.subheader("Score Relationships")
    
    score_pair = st.selectbox(
        "Select score pair to compare:",
        options=[
            "Math vs Reading", 
            "Math vs Writing", 
            "Reading vs Writing"
        ]
    )
    
    fig, ax = plt.subplots(figsize=(8, 6))
    
    if score_pair == "Math vs Reading":
        sns.scatterplot(data=filtered_df, x='math score', y='reading score', hue='gender', ax=ax)
    elif score_pair == "Math vs Writing":
        sns.scatterplot(data=filtered_df, x='math score', y='writing score', hue='gender', ax=ax)
    else:
        sns.scatterplot(data=filtered_df, x='reading score', y='writing score', hue='gender', ax=ax)
    
    st.pyplot(fig)

# Download button
st.sidebar.download_button(
    label="Download Filtered Data",
    data=filtered_df.to_csv(index=False).encode('utf-8'),
    file_name="filtered_student_performance.csv",
    mime="text/csv"
)