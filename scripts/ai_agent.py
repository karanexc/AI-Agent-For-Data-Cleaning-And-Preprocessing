# import openai
# import pandas as pd
# from dotenv import load_dotenv
# import os
# from langchain_openai import OpenAI
# from langgraph.graph import StateGraph, END
# from pydantic import BaseModel

# ## Load api from .env file
# load_dotenv()
# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# if not OPENAI_API_KEY:
#     raise ValueError("OPENAI_API_KEY not found in environment variables. Please set it in your .env file.")

# ## Define AI Model
# llm = OpenAI(openai_api_key=OPENAI_API_KEY, temperature=0)

# class CleaningState(BaseModel):
#     """State schema defining input and output for LangGraph agent"""
#     input_data: str
#     structured_response: str = ""

# class AIAgent:
#     def __init__(self):
#         self.graph = self.create_graph()

#     def create_graph(self):
#         """Create a LangGraph state graph for the AI agent."""
#         graph = StateGraph(CleaningState)

#         def agent_logic(state: CleaningState) -> CleaningState:
#             """Processes input and returnes a structured response"""
#             response = llm.invoke(state.input_text)
#             return CleaningState(input_text=state.input_text, structured_response=response)
        
#         graph.add_node("cleaning_agent", agent_logic)
#         graph.add_edge("cleaning_agent", END)
#         graph.set_entry_point("cleaning_agent")
#         return graph.compile()
    
#     def process_data(self, df, batch_size=20):
#         """Processes data in batches to avoid OpenAI's token limit"""
#         cleaned_response = []

#         for i in range(0, len(df), batch_size):
#             df_batch = df.iloc[i:i+batch_size]

#             prompt = f"""
#             You are a data cleaning assistant. Here is a batch of data:

#             {df_batch.to_string(index=False)}

#             Identify the missing values, choose the best imputation strategy (mean, mode, median),
#             remove duplicates, and format text correctly.

#             Return the cleaned data as a structured text
#             """

#             state = CleaningState(input_text=prompt, structured_response="")
#             result = self.graph.invoke(state)

#             if isinstance(response, dict):
#                 response = CleaningState(**response)

#             cleaned_response.append(result.structured_response)
        
#         return "\n".join(cleaned_response)

# import os
# from dotenv import load_dotenv
# from langchain_openai import ChatOpenAI

# # Load API Key
# load_dotenv()
# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# if not OPENAI_API_KEY:
#     raise ValueError("OPENAI_API_KEY not found in .env file")

# # Initialize LLM
# llm = ChatOpenAI(
#     openai_api_key=OPENAI_API_KEY,
#     model="gpt-4o-mini",
#     temperature=0
# )

# class AIAgent:

#     def process_data(self, df, batch_size=20):

#         cleaned_chunks = []

#         for i in range(0, len(df), batch_size):
#             df_batch = df.iloc[i:i + batch_size]

#             prompt = f"""
# You are a professional data cleaning assistant.

# Clean the following table and return ONLY valid CSV.

# {df_batch.to_csv(index=False)}
# """

#             try:
#                 response = llm.invoke(prompt)
#                 cleaned_chunks.append(response.content.strip())

#             except Exception as e:
#                 print("OpenAI Error:", e)
#                 return df  # fallback to original df

#         return "\n".join(cleaned_chunks)

import os
import json
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# -------------------------------------------------
# Load API Key
# -------------------------------------------------
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY not found in .env file")

# -------------------------------------------------
# Initialize LLM
# -------------------------------------------------
llm = ChatOpenAI(
    openai_api_key=OPENAI_API_KEY,
    model="gpt-4o-mini",
    temperature=0
)


class AIAgent:
    """
    AI Agent analyzes cleaned dataframe and provides structured insights.
    It does NOT rewrite the dataframe.
    """

    def process_data(self, df, batch_size=20):

        try:
            # Convert dataframe to CSV string (safe for prompt)
            sample_data = df.head(batch_size).to_csv(index=False)

            prompt = f"""
You are a professional data quality analyst.

Below is a cleaned dataset sample:

{sample_data}

Analyze the dataset and return STRICT JSON only in this format:

{{
  "detected_issues": [
    "issue 1",
    "issue 2"
  ],
  "recommended_actions": [
    "recommendation 1",
    "recommendation 2"
  ],
  "data_quality_score": "Low/Medium/High"
}}

Do NOT return explanation text.
Return ONLY valid JSON.
"""

            response = llm.invoke(prompt)

            content = response.content.strip()

            # Try parsing JSON safely
            try:
                parsed_json = json.loads(content)
                return parsed_json
            except json.JSONDecodeError:
                # If GPT returns invalid JSON, return raw output
                return {
                    "detected_issues": [],
                    "recommended_actions": [],
                    "data_quality_score": "Unknown",
                    "raw_ai_output": content
                }

        except Exception as e:
            return {
                "detected_issues": [],
                "recommended_actions": [],
                "data_quality_score": "Error",
                "error": str(e)
            }