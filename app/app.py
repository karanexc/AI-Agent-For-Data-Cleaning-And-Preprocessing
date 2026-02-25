# import streamlit as st
# import requests
# import pandas as pd
# import json
# from io import StringIO

# ## FastAPI backend URL
# FASTAPI_URL = "http://127.0.0.1:8000"

# ## Streamit UI Config
# st.set_page_config(page_title="AI-Powered Data Cleaning App", layout="wide")

# ## sidebar
# st.sidebar.header("Data Source Selection")
# data_source = st.sidebar.radio(
#     "Select Data Source",
#     ["Upload CSV/Excel", "Database Query", "API Endpoint"],
#     index=0
# )

# ## Main title 
# st.markdown("""
#             # ** AI-Powered Data Cleaning App **
#             # *Clean your data effortlessly with AI-powered processing!*
#             # """)

# ## Handling CSV/Excel Upload
# if data_source == "Upload CSV/Excel":
#     st.subheader("Upload CSV or Excel File")
#     uploaded_file = st.file_uploader("Choose a CSV or Excel file", type=["csv", "xlsx"])

#     if uploaded_file is not None:
#         file_extension = uploaded_file.name.split(".")[-1]
#         if file_extension =="csv":
#             df = pd.read_csv(uploaded_file)
#         else:
#             df = pd.read_excel(uploaded_file)

#         st.write("### Raw Data Preview")
#         st.dataframe(df)

#         if st.button("Clean Data"):
#             files = {"file": {uploaded_file.name, uploaded_file.getvalue()}}
#             response = requests.post(f"{FASTAPI_URL}/clean-data", files=files)

#             if response.status_code == 200:
#                 st.subheader(" Raw API Response (Debugging)")
#                 st.json(response.json())

#                 ## Parse cleaned data from response
#                 try:
#                     cleaned_data_raw = response.json()["cleaned_data"]
#                     if isinstance(cleaned_data_raw, str):
#                         cleaned_data = pd.DataFrame(json.loads(cleaned_data_raw))
#                     else:
#                         cleaned_data = pd.DataFrame(cleaned_data_raw)

#                     st.subheader("Cleaned Data Preview")
#                     st.dataframe(cleaned_data)
#                 except Exception as e:
#                     st.error(f"Error parsing cleaned data: {e}")
#             else:
#                 st.error(f"Failed to clean data.")

# ## Handling Database Query
# elif data_source == "Database Query":
#     st.subheader("Enter Database Query")
#     db_url = st.text_input("Database connection URL:", "postgresql://user:password@localhost:5432/db")
#     query = st.text_area("SQL Query:", "SELECT * FROM public.my_table;")

#     if st.button("Fetch and Clean Data"):
#         response = requests.post(f"{FASTAPI_URL}/clean-db", json={"db_url": db_url, "query": query})

#         if response.status_code == 200:
#             st.subheader("Raw API Response (Debugging)")
#             st.json(response.json())

#             try:
#                 cleaned_data_raw = response.json()["cleaned_data"]
#                 if isinstance(cleaned_data_raw, str):
#                     cleaned_data = pd.DataFrame(json.loads(cleaned_data_raw))
#                 else:
#                     cleaned_data = pd.DataFrame(cleaned_data_raw)

#                 st.subheader("Cleaned Data")
#                 st.dataframe(cleaned_data)
#             except Exception as e:
#                 st.error(f"Error parsing cleaned data: {e}")
#         else:
#             st.error(f"Failed to fetch and clean data. Error: {response.text}")

# ## Handling API Endpoint
# elif data_source == "API Data":
#     st.subheader("Fetch Data from API")
#     api_url = st.text_input("Enter API Endpoint:", "https://jsonplaceholder.typicode.com/posts")

#     if st.button("Fetch and Clean API Data"):
#         response = requests.post(f"{FASTAPI_URL}/clean-api", json={"api_url": api_url})

#         if response.status_code == 200:
#             st.subheader("Raw API Response (Debugging)")
#             st.json(response.json())

#             try:
#                 cleaned_data_raw = response.json()["cleaned_data"]
#                 if isinstance(cleaned_data_raw, str):
#                     cleaned_data = pd.DataFrame(json.loads(cleaned_data_raw))
#                 else:
#                     cleaned_data = pd.DataFrame(cleaned_data_raw)

#                 st.subheader("Cleaned API Data")
#                 st.dataframe(cleaned_data)
#             except Exception as e:
#                 st.error(f"Error parsing cleaned data")
#         else:
#             st.error(f"Failed to fetch and clean API data. Error: {response.text}")

# ### Footer
# st.markdown("""
#             ---
#             *Built with **Streamlit** and **FastAPI** | Powered by **OpenAI's GPT-3.5** for AI-driven data cleaning*
#             """)

import streamlit as st
import requests
import pandas as pd

# FastAPI backend URL
FASTAPI_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="AI-Powered Data Cleaning App", layout="wide")

# Sidebar
st.sidebar.header("Data Source Selection")
data_source = st.sidebar.radio(
    "Select Data Source",
    ["Upload CSV/Excel", "Database Query", "API Endpoint"],
    index=0
)

st.title("🚀 AI-Powered Data Cleaning App")
st.markdown("Clean your data effortlessly with AI-powered analysis.")

# --------------------------------------------------
# 1️⃣ FILE UPLOAD
# --------------------------------------------------
if data_source == "Upload CSV/Excel":

    st.subheader("Upload CSV or Excel File")
    uploaded_file = st.file_uploader("Choose a CSV or Excel file", type=["csv", "xlsx"])

    if uploaded_file is not None:

        # Preview raw file
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        st.subheader("Raw Data Preview")
        st.dataframe(df)

        if st.button("Clean Data"):

            files = {
                "file": (
                    uploaded_file.name,
                    uploaded_file.getvalue(),
                    uploaded_file.type
                )
            }

            response = requests.post(f"{FASTAPI_URL}/clean-data", files=files)

            if response.status_code == 200:
                result = response.json()

                # Rule Cleaned Data
                st.subheader("✅ Rule-Based Cleaned Data")
                cleaned_df = pd.DataFrame(result["rule_cleaned_data"])
                st.dataframe(cleaned_df)

                # AI Analysis
                st.subheader("🤖 AI Data Quality Analysis")
                st.json(result["ai_analysis"])

            else:
                st.error(f"Error: {response.text}")


# --------------------------------------------------
# 2️⃣ DATABASE QUERY
# --------------------------------------------------
elif data_source == "Database Query":

    st.subheader("Database Query")
    db_url = st.text_input(
        "Database URL",
        "postgresql://postgres:password@localhost:5432/ai_agent_db"
    )

    query = st.text_area(
        "SQL Query",
        "SELECT * FROM public.my_table ORDER BY id ASC;"
    )

    if st.button("Fetch and Clean Data"):

        response = requests.post(
            f"{FASTAPI_URL}/clean-db",
            json={"db_url": db_url, "query": query}
        )

        if response.status_code == 200:
            result = response.json()

            st.subheader("✅ Rule-Based Cleaned Data")
            cleaned_df = pd.DataFrame(result["rule_cleaned_data"])
            st.dataframe(cleaned_df)

            st.subheader("🤖 AI Data Quality Analysis")
            st.json(result["ai_analysis"])

        else:
            st.error(f"Error: {response.text}")


# --------------------------------------------------
# 3️⃣ API ENDPOINT
# --------------------------------------------------
elif data_source == "API Endpoint":

    st.subheader("Fetch Data from API")
    api_url = st.text_input(
        "API URL",
        "https://jsonplaceholder.typicode.com/posts"
    )

    if st.button("Fetch and Clean API Data"):

        response = requests.post(
            f"{FASTAPI_URL}/clean-api",
            json={"api_url": api_url}
        )

        if response.status_code == 200:
            result = response.json()

            st.subheader("✅ Rule-Based Cleaned Data")
            cleaned_df = pd.DataFrame(result["rule_cleaned_data"])
            st.dataframe(cleaned_df)

            st.subheader("🤖 AI Data Quality Analysis")
            st.json(result["ai_analysis"])

        else:
            st.error(f"Error: {response.text}")


# Footer
st.markdown("---")
st.markdown(
    "Built with **Streamlit + FastAPI + OpenAI GPT** | AI-Powered Data Quality Platform"
)