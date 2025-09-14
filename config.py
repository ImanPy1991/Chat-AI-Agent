import os
from dotenv import load_dotenv

# .env file contains OPENAI API KEY
apiKey = load_dotenv()
#print(f'it is API KEY from OpenAI : {apiKey}')

def load_configuration():
    return {
        "OPENAI_API_KEY": os.getenv("OPENAI_API_KEY"),
        "VECTOR_DB_PATH": "vectors.index",
        "SQLITE_DB_PATH": "profiles.db",
        "WEB_SEARCH_API_KEY": os.getenv("SERPAPI_KEY"),
    }
