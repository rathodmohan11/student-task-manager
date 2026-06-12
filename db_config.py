import mysql.connector

def get_database_connection():
    # Ensure this line is indented with 4 spaces
    connection = mysql.connector.connect(
        host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user="4K1jPVocCfnDVcu.root",
        password="7781",
        database="student_task_manager",
        port= 4000
    )
    # This line must also be indented with 4 spaces to be inside the function
    return connection