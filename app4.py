from dotenv import load_dotenv
load_dotenv()
import streamlit as st
import os
import google.generativeai as genai
import sqlite3

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

#func to load gemenie pro model and provide sql query as response
def get_gemenie_response(question,prompt):
    model=genai.GenerativeModel("models/gemini-1.5-flash")
    response=model.generate_content([prompt[0],question])
    return response.text

#function to retrive query from sql db(take the query and hit the db)
def read_sql_query(sql,db):
    conn=sqlite3.connect(db)
    cursor=conn.cursor()
    cursor.execute(sql)
    rows=cursor.fetchall()
    conn.commit()
    conn.close()
    for row in rows:
        print(row)
    return rows

# function to clean the SQL string returned by Gemini
def clean_sql(sql_text):
    # remove ```sql and ``` markers
    sql_text = sql_text.replace("```sql", "").replace("```", "")
    # remove extra "SQL" words and strip whitespace
    sql_text = sql_text.replace("SQL", "").strip()
    return sql_text


#define your prompt
prompt=[
    """
   You are an expert in converting english question to SQL query!
   The SQL database has the name STUDENT and has the following columns - NAME, CLASS
   , SECTION and MARKS \n\nFor example.\nEXAMPLE 1- How many entries of records are present?,
   the SQL command will be something like this SELECT COUNT(*) FROM STUDENT; \nExampl 2-Tell me all the students studying in Data Science class?,
   the SQL command will be something like this SELECT * FROM STUDENT where CLASS="Data Science";
   also the sql code should not have ``` in beginning or end and sql word in the output.
"""
]

#streamlit app
st.set_page_config(page_title="I can Retrieve any SQL Query")
st.header("Gemini App To Retrieve SQL Query")

question=st.text_input("Input:",key="input")
submit=st.button("Ask the question")

#when user clicks the button
if submit:
    response = get_gemenie_response(question, prompt)
    
    st.subheader("Generated SQL Query:")
    st.code(response)  # show what Gemini generated

    # Clean SQL before executing
    sql_query = clean_sql(response)

    try:
        data = read_sql_query(sql_query, "student.db")
    except Exception as e:
        st.error(f"Error executing SQL: {e}")
        data = []

    if data:
        st.subheader("Query Results:")
        for row in data:
        # simply show the whole tuple
            st.write(row)

    else:
        st.write("No results found or query failed.")
