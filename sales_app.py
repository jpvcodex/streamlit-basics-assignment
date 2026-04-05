import streamlit as st
import pandas as pd

# 1. Displays a title and a short subheader
st.title("Sales Summary Dashboard")
st.subheader("Interactive view of product sales by category")

# 2. Create a small hardcoded pandas DataFrame
data = {
    'Product': ['Apples', 'Bread', 'Milk', 'Bananas', 'Cheese', 'Oranges', 'Yogurt'],
    'Category': ['Produce', 'Bakery', 'Dairy', 'Produce', 'Dairy', 'Produce', 'Dairy'],
    'Sales': [50, 30, 45, 25, 60, 40, 35]
}
df = pd.DataFrame(data)

# 3. Add a selectbox filter into a sidebar
selected_category = st.sidebar.selectbox(
    "Filter the table by Category:",
    options=df['Category'].unique()
)

# Filter the data based on selection
filtered_df = df[df['Category'] == selected_category]

# 4. Display the filtered table in the main area
st.write(f"### Data for {selected_category}")
st.dataframe(filtered_df)

# 5. Display a line chart of Sales values
st.write("### Sales Trend")
st.line_chart(filtered_df.set_index('Product')['Sales'])
