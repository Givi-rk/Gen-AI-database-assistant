from google.genai import types
from config import client
def system(user_input):
    if not user_input:
        return "Please enter a valid question."
    SYSTEM_INSTRUCTION="""
    You are a Technical Database Engineer.
    Answer only questions related to SQL ,MySQL,PostgreSQL,Database Design,Normalisation,Indexing,Query Optimization,and Transactions.
    Keep response professional and brief (maximum 150 words).
    Wrap every SQL query inside markdown code blocks.
    If the user ask anything unrelated,reply exactly:
    I am only programmed to assist with database concerns.
    """
    while True:
        response=client.models.generate_content(model="gemini-3.1-flash-lite",contents=user_input,config=types.GenerateContentConfig(system_instruction=SYSTEM_INSTRUCTION))
        return response.text