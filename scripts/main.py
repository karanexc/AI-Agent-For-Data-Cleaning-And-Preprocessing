from data_ingestion import DataIngestion
from data_cleaning import DataCleaning
from ai_agent import AIAgent

## Database configuration

DB_USER = "postgres"
DB_PASSWORD = "996765"  # <-- change this
DB_HOST = "localhost"
DB_PORT = "5432"    
DB_NAME = "ai_agent_db"

DB_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

## Initialize components
ingestion = DataIngestion(DB_URL)
cleaner = DataCleaning()   
ai_agent = AIAgent()

### Load and clean CSV Data
df_csv = ingestion.load_csv("sample_data.csv")
if df_csv is not None:
    print("\n ✅ Cleaning CSV Data")
    df_csv = cleaner.clean_data(df_csv)
    df_csv = ai_agent.process_data(df_csv)
    print("\n✅ Cleaned CSV Data:", df_csv)

### Load and clean Excel Data
df_excel = ingestion.load_excel("sample_data.xlsx")
if df_excel is not None:
    print("\n ✅ Cleaning Excel Data")
    df_excel = cleaner.clean_data(df_excel)
    df_excel = ai_agent.process_data(df_excel)
    print("\n✅ Cleaned Excel Data:", df_excel)

## Load and clean Database Data
df_db = ingestion.load_from_database("SELECT * FROM public.my_table;")
if df_db is not None:
    print("\n ✅ Cleaning Database Data")
    df_db = cleaner.clean_data(df_db)
    df_db = ai_agent.process_data(df_db)
    print("\n✅ AI-Cleaned Database Data:", df_db)

## Fetch and Clean API Data
## Fetch API Data
API_URL = "https://jsonplaceholder.typicode.com/posts"
df_api = ingestion.fetch_from_api(API_URL)

if df_api is not None:
    print("\n Cleaning API Data")

    ## Keep only first N rows to avoid token overflow
    df_api = df_api.head(30)

    ## reduce long text fields before sending to OPENAI
    if "body" in df_api.columns:
        df_api["body"] = df_api["body"].apply(lambda x: x[:100] + "..." if isinstance(x,str) else x)  # keep only first 100 chars

    df_api = cleaner.clean_data(df_api)
    df_api = ai_agent.process_data(df_api)

    print("\n✅ Cleaned API Data:", df_api)


