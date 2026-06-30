from google.genai import types
from config import client
import re
def translate_table_name(user_input):
    if not user_input.strip():
        return "Please enter a valid description."
    prompt=f"""
    You are a MySQL table name generator.
    Rules:
    -Return only the table name.
    -Lowercase only
    -Plural
    -Snake_case
    -No explanation
    -No punctuation
    -No markdown
    Examples:
    Input: I want to store detail records about our clients
    Output: customers

    Input: table for holding items in the shop warehouse
    Output: products

    Input: employee information
    Output: employees

    Input: customer shipping addresses
    Output: customer_addresses

    Input: orders placed by customers
    Output: purchase_orders

    Input: supplier details
    Output: suppliers

    Input: student records
    Output: students

    Input: hospital patient information
    Output: patients

    Input: teacher records
    Output: teachers

    Input: ice cream flavours
    Output: flavours

    Now convert:
    Input:{user_input}
    Output:
    """
    for _ in range(3):
        response=client.models.generate_content(model="gemini-3.1-flash-lite",contents=prompt,config=types.GenerateContentConfig(temperature=0.0))
        table_name=response.text.strip()
        if re.fullmatch(r"[a-z_]+",table_name):
            return table_name
    return "Failed to generate a valid table name."

