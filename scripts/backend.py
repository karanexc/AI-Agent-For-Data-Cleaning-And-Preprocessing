# import sys
# import os
# import pandas as pd
# import io
# import aiohttp
# from fastapi import FastAPI, UploadFile, File, Query, HTTPException
# from sqlalchemy import create_engine
# from pydantic import BaseModel
# import requests

# ## Ensure the scripts folder is in Python's path
# sys.path.append(os.path.abspath(os.path.dirname(__file__    )))

# from scripts.ai_agent import AIAgent
# from scripts.data_cleaning import DataCleaning

# app = FastAPI()

# ## Initialize AI Agent and Data Cleaning
# ai_agent = AIAgent()
# cleaner = DataCleaning()

# ## CSV/Excel Cleaning Endpoint
# @app.post("/clean-data")
# async def clean_data(file: UploadFile = File(...)):
#     """Receives file from UI, cleans it using rule-based & AI methods, and returns cleaned rows"""
#     try:
#         contents = await file.read()
#         file_extension = file.filename.split(".")[-1]

#         ## load file into pandas dataframe
#         if file_extension == "csv":
#             df = pd.read_csv(io.StringIO(contents.decode("utf-8")))
#         elif file_extension == "xlsx":
#             df = pd.read_excel(io.BytesIO(contents))
#         else:
#             raise HTTPException(status_code=400, detail="Unsupported file type. Please upload CSV or Excel files.")
        
#         ## Step 1 =-> Rule-based cleaning
#         df_cleaned = cleaner.clean_data(df)

#         ## Step 2 -> AI Agent cleaning
#         df_ai_cleaned = ai_agent.process_data(df_cleaned)

#         ## Ensure AI output is a dataframe
#         if isinstance(df_ai_cleaned, str):
#             from io import StringIO
#             df_ai_cleaned = pd.read_csv(StringIO(df_ai_cleaned))

#         return {"cleaned_data": df_ai_cleaned.to_dict(orient="records")}
    
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=f"Error processing file: {e}")
    
# ## Database Query Cleaning Endpoint

# class DBQuery(BaseModel):
#     db_url: str
#     query: str

# @app.post("/clean-db")
# async def clean_db(query: DBQuery):
#     """Fetches data from a database, cleans it using AI, and returns JSON"""
#     try:
#         engine = create_engine(query.db_url)
#         df = pd.read_sql(query.query, engine)

#         ## step 1 -> Rule-based cleaning
#         df_cleaned = cleaner.clean_data(df)

#         ## step 2 -> AI Agent cleaning
#         df_ai_cleaned = ai_agent.process_data(df_cleaned)

#         ## Convert AI output to DataFrame if it's a string
#         if isinstance(df_ai_cleaned, str):
#             from io import StringIO
#             df_ai_cleaned = pd.read_csv(StringIO(df_ai_cleaned))
        
#         return {"cleaned_data": df_ai_cleaned.to_dict(orient="records")}
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=f"Error connecting to database or processing query: {e}")
    

# ### API Cleaning Endpoint

# class APIRequest(BaseModel):
#     api_url: str

# @app.post("/clean-api")
# async def clean_api(api_request: APIRequest):
#     """Fetches data from an API, cleans it using AI, and returns JSON"""
#     try:
#         async with aiohttp.ClientSession() as session:
#             async with session.get(api_request.api_url) as response:
#                 if response.status != 200:
#                     raise HTTPException(status_code=400, detail=f"API request failed with status code API")
#                 data = await response.json()
#                 df = pd.DataFrame(data)

#                 ## Step 1 -> Rule-based cleaning
#                 df_cleaned = cleaner.clean_data(df)

#                 ## Step 2 -> AI Agent cleaning
#                 df_ai_cleaned = ai_agent.process_data(df_cleaned)

#                 ## Convert AI output to DataFrame if it's a string
#                 if isinstance(df_ai_cleaned, str):
#                     from io import StringIO
#                     df_ai_cleaned = pd.read_csv(StringIO(df_ai_cleaned))

#                 return {"cleaned_data": df_ai_cleaned.to_dict(orient="records")}
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=f"Error fetching or processing API data: {e}")
    
# ### Run the server

# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)

# import sys
# import os
# import pandas as pd
# import io
# import aiohttp
# import numpy as np
# from fastapi import FastAPI, UploadFile, File, HTTPException
# from sqlalchemy import create_engine
# from pydantic import BaseModel

# # Ensure scripts folder is in Python path
# sys.path.append(os.path.abspath(os.path.dirname(__file__)))

# from scripts.ai_agent import AIAgent
# from scripts.data_cleaning import DataCleaning

# app = FastAPI()

# # Initialize components
# ai_agent = AIAgent()
# cleaner = DataCleaning()


# # ============================================================
# # Utility Function: Make DataFrame JSON Safe
# # ============================================================

# def make_json_safe(df: pd.DataFrame):
#     df = df.replace([np.inf, -np.inf], np.nan)
#     df = df.fillna("")
#     return df


# # ============================================================
# # 1️⃣ FILE CLEANING ENDPOINT
# # ============================================================

# @app.post("/clean-data")
# async def clean_data(file: UploadFile = File(...)):
#     try:
#         contents = await file.read()
#         file_extension = file.filename.split(".")[-1].lower()

#         # Load file
#         if file_extension == "csv":
#             df = pd.read_csv(io.StringIO(contents.decode("utf-8")))
#         elif file_extension == "xlsx":
#             df = pd.read_excel(io.BytesIO(contents))
#         else:
#             raise HTTPException(
#                 status_code=400,
#                 detail="Unsupported file type. Upload CSV or Excel."
#             )

#         # Rule-based cleaning
#         df_cleaned = cleaner.clean_data(df)

#         # AI cleaning
#         df_ai_cleaned = ai_agent.process_data(df_cleaned)

#         # Convert AI output safely
#         if isinstance(df_ai_cleaned, str):
#             return {
#                 "rule_cleaned_data": make_json_safe(df_cleaned).to_dict(orient="records"),
#                 "ai_raw_response": df_ai_cleaned
#     }

#         # Make JSON safe
#         df_ai_cleaned = make_json_safe(df_ai_cleaned)

#         return {
#             "cleaned_data": df_ai_cleaned.to_dict(orient="records")
#         }

#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))


# # ============================================================
# # 2️⃣ DATABASE CLEANING ENDPOINT
# # ============================================================

# class DBQuery(BaseModel):
#     db_url: str
#     query: str


# @app.post("/clean-db")
# async def clean_db(request: DBQuery):
#     try:
#         engine = create_engine(request.db_url)
#         df = pd.read_sql(request.query, engine)

#         df_cleaned = cleaner.clean_data(df)
#         df_ai_cleaned = ai_agent.process_data(df_cleaned)

#         if isinstance(df_ai_cleaned, str):
#             try:
#                 from io import StringIO
#                 df_ai_cleaned = pd.read_csv(StringIO(df_ai_cleaned))
#             except Exception:
#                 df_ai_cleaned = df_cleaned

#         df_ai_cleaned = make_json_safe(df_ai_cleaned)

#         return {
#             "cleaned_data": df_ai_cleaned.to_dict(orient="records")
#         }

#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))


# # ============================================================
# # 3️⃣ API CLEANING ENDPOINT
# # ============================================================

# class APIRequest(BaseModel):
#     api_url: str


# @app.post("/clean-api")
# async def clean_api(request: APIRequest):
#     try:
#         async with aiohttp.ClientSession() as session:
#             async with session.get(request.api_url) as response:

#                 if response.status != 200:
#                     raise HTTPException(
#                         status_code=400,
#                         detail=f"API request failed with status {response.status}"
#                     )

#                 data = await response.json()
#                 df = pd.DataFrame(data)

#         df_cleaned = cleaner.clean_data(df)
#         df_ai_cleaned = ai_agent.process_data(df_cleaned)

#         if isinstance(df_ai_cleaned, str):
#             try:
#                 from io import StringIO
#                 df_ai_cleaned = pd.read_csv(StringIO(df_ai_cleaned))
#             except Exception:
#                 df_ai_cleaned = df_cleaned

#         df_ai_cleaned = make_json_safe(df_ai_cleaned)

#         return {
#             "cleaned_data": df_ai_cleaned.to_dict(orient="records")
#         }

#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))


# # ============================================================
# # RUN SERVER
# # ============================================================

# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)

import sys
import os
import pandas as pd
import io
import aiohttp
from fastapi import FastAPI, UploadFile, File, HTTPException
from sqlalchemy import create_engine
from pydantic import BaseModel
import numpy as np

# Ensure scripts folder path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from scripts.ai_agent import AIAgent
from scripts.data_cleaning import DataCleaning

app = FastAPI()

ai_agent = AIAgent()
cleaner = DataCleaning()


# -----------------------------
# Utility: JSON Safe DataFrame
# -----------------------------
def make_json_safe(df: pd.DataFrame) -> pd.DataFrame:
    df = df.replace([np.inf, -np.inf], None)
    df = df.where(pd.notnull(df), None)
    return df


# -----------------------------
# FILE CLEANING ENDPOINT
# -----------------------------
@app.post("/clean-data")
async def clean_data(file: UploadFile = File(...)):

    try:
        contents = await file.read()
        ext = file.filename.split(".")[-1].lower()

        if ext == "csv":
            df = pd.read_csv(io.StringIO(contents.decode("utf-8")))
        elif ext == "xlsx":
            df = pd.read_excel(io.BytesIO(contents))
        else:
            raise HTTPException(status_code=400, detail="Upload CSV or Excel file.")

        # Rule-based cleaning
        df_cleaned = cleaner.clean_data(df)
        df_cleaned = make_json_safe(df_cleaned)

        # AI analysis (returns dict)
        ai_analysis = ai_agent.process_data(df_cleaned)

        return {
            "rule_cleaned_data": df_cleaned.to_dict(orient="records"),
            "ai_analysis": ai_analysis
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# -----------------------------
# DATABASE CLEANING ENDPOINT
# -----------------------------
class DBQuery(BaseModel):
    db_url: str
    query: str


@app.post("/clean-db")
async def clean_db(payload: DBQuery):

    try:
        engine = create_engine(payload.db_url)
        df = pd.read_sql(payload.query, engine)

        df_cleaned = cleaner.clean_data(df)
        df_cleaned = make_json_safe(df_cleaned)

        ai_analysis = ai_agent.process_data(df_cleaned)

        return {
            "rule_cleaned_data": df_cleaned.to_dict(orient="records"),
            "ai_analysis": ai_analysis
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# -----------------------------
# API CLEANING ENDPOINT
# -----------------------------
class APIRequest(BaseModel):
    api_url: str


@app.post("/clean-api")
async def clean_api(payload: APIRequest):

    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(payload.api_url) as response:

                if response.status != 200:
                    raise HTTPException(status_code=400, detail="API request failed")

                data = await response.json()
                df = pd.DataFrame(data)

                df_cleaned = cleaner.clean_data(df)
                df_cleaned = make_json_safe(df_cleaned)

                ai_analysis = ai_agent.process_data(df_cleaned)

                return {
                    "rule_cleaned_data": df_cleaned.to_dict(orient="records"),
                    "ai_analysis": ai_analysis
                }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# -----------------------------
# RUN SERVER
# -----------------------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)