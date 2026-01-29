import mysql.connector

mycon = mysql.connector.connect(
    host = '127.0.0.1',
    user = 'root',
    password = 'hope202019',
    port = 3306,
    database = 'CBT_Database'
)

mycursor = mycon.cursor()
if mycursor:
    print('Yes conecction is Available')
else:
    print('Connection not Avalaible')

mycursor.execute("CREATE DATABASE IF NOT EXISTS CBT_Database")
print("Database 'CBT_Database' created or already exists.")

mycursor.execute("use CBT_Database")

mycursor.execute("""
CREATE TABLE IF NOT EXISTS Users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    role ENUM('Admin', 'Student') NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# mycursor.execute("""
# CREATE TABLE IF NOT EXISTS Admin (
#     admin_id INT AUTO_INCREMENT PRIMARY KEY,
#     user_id INT NOT NULL,
#     full_name VARCHAR(100),
#     email VARCHAR(100) UNIQUE,
#     FOREIGN KEY (user_id) REFERENCES Users(user_id) ON DELETE CASCADE
# )
# """)

# mycursor.execute("""
# CREATE TABLE IF NOT EXISTS Students (
#     student_id INT AUTO_INCREMENT PRIMARY KEY,
#     user_id INT NOT NULL,
#     full_name VARCHAR(100),
#     email VARCHAR(100) UNIQUE,
#     class VARCHAR(50),
#     FOREIGN KEY (user_id) REFERENCES Users(user_id) ON DELETE CASCADE
# )
# """)

# mycursor.execute("""
# CREATE TABLE IF NOT EXISTS Subjects (
#     subject_id INT AUTO_INCREMENT PRIMARY KEY,
#     subject_name VARCHAR(100) NOT NULL UNIQUE,
#     description TEXT
# )
# """)

# mycursor.execute("""
# CREATE TABLE IF NOT EXISTS ExamQuestions (
#     question_id INT AUTO_INCREMENT PRIMARY KEY,
#     subject_id INT NOT NULL,
#     question_text TEXT NOT NULL,
#     option_a VARCHAR(255),
#     option_b VARCHAR(255),
#     option_c VARCHAR(255),
#     option_d VARCHAR(255),
#     correct_option ENUM('A','B','C','D'),
#     FOREIGN KEY (subject_id) REFERENCES Subjects(subject_id) ON DELETE CASCADE
# )
# """)

# mycursor.execute("""
# CREATE TABLE IF NOT EXISTS Results (
#     result_id INT AUTO_INCREMENT PRIMARY KEY,
#     student_id INT NOT NULL,
#     subject_id INT NOT NULL,
#     score INT,
#     taken_on TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
#     FOREIGN KEY (student_id) REFERENCES Students(student_id) ON DELETE CASCADE,
#     FOREIGN KEY (subject_id) REFERENCES Subjects(subject_id) ON DELETE CASCADE
# )
# """)

# mycursor.execute("""
# CREATE TABLE IF NOT EXISTS Sessions (
#     session_id INT AUTO_INCREMENT PRIMARY KEY,
#     student_id INT NOT NULL,
#     subject_id INT NOT NULL,
#     start_time DATETIME,
#     end_time DATETIME,
#     status ENUM('Ongoing','Completed','Missed') DEFAULT 'Ongoing',
#     FOREIGN KEY (student_id) REFERENCES Students(student_id) ON DELETE CASCADE,
#     FOREIGN KEY (subject_id) REFERENCES Subjects(subject_id) ON DELETE CASCADE
# )
# """)

# print("All tables created successfully!")


# # mycursor.execute("SHOW TABLES")

# # for table in mycursor:
# #     print(table)