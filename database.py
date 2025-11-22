import sqlite3
connection=sqlite3.connect('feedback.db')
cursor=connection.cursor()
cmd="""
CREATE TABLE IF NOT EXISTS feedback(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fullname TEXT NOT NULL,
    usn varchar(10) NOT NULL,
    contact TEXT NOT NULL,
    email TEXT NOT NULL,
    message text NOT NULL
)
    """
cursor.execute(cmd)
connection.commit()

cmd="INSERT INTO feedback(fullname,usn,contact,email,message) VALUES (?,?,?,?,?)"
cursor.execute(cmd,('avish','4MW23Ad005','7411045485','avish.23ad005@sode-edu.in','this is the good time to learn devops!'))
connection.commit()

f=cursor.execute("SELECT * FROM feedback").fetchall()
print(f)

connection.close()




