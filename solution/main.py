from flask import Flask, session, render_template, request, redirect
from flask_mysqldb import MySQL
import bcrypt


app = Flask(__name__)

app.secret_key = "asfdgfhgj"
app.config["MYSQL_HOST"] = "localhost"
app.config["MYSQL_USER"] = "root"
app.config["MYSQL_PASSWORD"] = ""
app.config["MYSQL_DB"] = "message_db"

mysql = MySQL(app)

@app.route(   "/", methods=["GET","POST"])
def sendmessage():

    if request.method ==("POST"):
        fullname =request.form("fullname")
        email =request.form("email")
        phonenumber =request.form("phonenumber")
        emailsubjects =request.form("emailsubjects")
        sendmessage =request.form("sendmessage")

        cur=mysql.connection.cursor()

        cur.execute(
            "INSERT INTO USERS(fullname, email, phonenumber, emailsubjects, sendmessage) VALUES (%s,%s,%s.%s,%s)",
            (fullname, email, phonenumber, emailsubjects, sendmessage, hashed)
        )

        cur.mysql.commit()

        cur.close()

        return redirect("send message")
    return render_template("Contact.html")


@app.route( "/send message", methods=["GET","POST"])
def sendmessage():

    if request.method =="POST":
        fullname = request.form("fullname")
        email = request.form("email")
        phonenumber = request.form("phonenumber")
        emailsubjects = request.form("emailsubjects")
        sendmessage = request.form("sendmessage")

        cur=mysql.connection.cursor()

        cur.execute("SELECT * FROM USERS WHERE email=%s", (email,))

        return redirect("send message")
    render_template("Contact.html")

       USERS = cur.fetchone()
       cur.close()

 if __name__=="__main__":
        app.run(debug= True)







