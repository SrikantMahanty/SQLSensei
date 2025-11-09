from tools.query_executer import execute_sql_query
from tools.data_reasoner import reason_chain
from tools.db_tools import create_temp_mysql_db_from_dump, drop_temp_mysql_db
from agents.simple_bot import model  # your LLM model for generating SQL
from tools.visualizer import generate_chart_from_result


class DataAnalystAgent:
    """
    The Data Analyst Agent:
    - Converts natural language questions into SQL
    - Executes SQL queries on the uploaded database
    - Analyzes and explains results in natural language
    - Generates charts if data is suitable
    """

    def __init__(self, db_dump_path: str):
        """Initialize and create a temporary database from the uploaded dump"""
        self.db_info = create_temp_mysql_db_from_dump(db_dump_path)

    def answer_question(self, question: str):
        """Generate SQL, execute it, explain results, and create a chart if possible"""
        
        # Step 1: Generate SQL from question
        sql_prompt = f"Write an SQL query to answer: {question}"
        sql_query = model.invoke(sql_prompt)

        # Step 2: Execute SQL query
        result = execute_sql_query(self.db_info, sql_query)

        # Step 3: Analyze the result using reason_chain
        analysis = reason_chain.invoke({
            "question": question,
            "result": result
        })

        # Step 4: Try generating a chart (if data is suitable)
        chart_info = generate_chart_from_result(result, question)

        # Step 5: Return everything together
        return {
            "query": sql_query,
            "result": result,
            "answer": analysis,
            "chart": chart_info
        }

    def cleanup(self):
        """Drop the temporary database when done"""
        drop_temp_mysql_db(self.db_info)
