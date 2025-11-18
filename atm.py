import mysql.connector as a
import os
from pwinput import pwinput
from tabulate import tabulate

con = a.connect(host="localhost",user="root",passwd="your_database_pswd",database="atm")
c = con.cursor()

deposit = """CREATE TABLE IF NOT EXISTS deposit (user_name VARCHAR(255), depo_amount INT DEFAULT 0)"""

signup = """CREATE TABLE IF NOT EXISTS signup_user_data (user_name VARCHAR(50), user_id INT(10))"""
signin = """CREATE TABLE IF NOT EXISTS signin_user_data (user_name VARCHAR(50), user_id INT(10))"""

c.execute(deposit)
c.execute(signup)
c.execute(signin)
c.close()

def signup():
    print("""
            =======================================================================-
                                   <<<<<PLEASE SIGN UP>>>>>
            =======================================================================
          """)
    z = input("ENTER THE USERNAME:")
    x = pwinput("ENTER THE PIN:")
    data = (z, x)

    sql = 'INSERT INTO signup_user_data (user_name, user_id) VALUES (%s, %s)'
    cur = con.cursor()
    cur.execute(sql, data)
    con.commit()

    # ADD THIS → Create deposit row for new user
    sql2 = "INSERT INTO deposit (user_name, depo_amount) VALUES (%s, 0)"
    cur.execute(sql2, (z,))
    con.commit()

    print("""
              ===================================================================-
                                  <<<<< SIGN UP SUCCESSFULLY>>>>>
              ===================================================================
          """)
    print(">------------------------------------------------------------------------------------<")
    signin()

def signin():
    print("""
            =======================================================================
                                   <<<<<PLEASE SIGN IN>>>>>
            =======================================================================
          """)
    while True:
        q = input("ENTER THE USERNAME:")
        w = pwinput("ENTER PIN:")
        sql = 'SELECT * FROM signup_user_data WHERE user_name = %s AND user_id = %s'
        data = (q, w)
        cur = con.cursor()
        cur.execute(sql, data)
        user = cur.fetchone()

        if user:
            print("""
                  =================================================================
                                     {{SIGN IN SUCCESSFULLY}}
                  =================================================================
              """)
            os.system("cls")
            print(">-------------------------------------------------------------------------------------<")
            main()
            break
        else:
            print("Wrong username or password. Please try again.")
            continue

def deposit_money():
    a = input("ENTER YOUR USER NAME:")
    b = input("ENTER MONEY YOU WANT TO DEPOSIT:")

    # Checking if user exists
    cur = con.cursor()
    cur.execute("SELECT * FROM deposit WHERE user_name = %s", (a,))
    row = cur.fetchone()

    # we are inserting new row if it didnt exist
    if not row:
        cur.execute("INSERT INTO deposit (user_name, depo_amount) VALUES (%s, 0)", (a,))
        con.commit()

    # FIX ORDER  amount first, username second
    sql = 'UPDATE deposit SET depo_amount = depo_amount + %s WHERE user_name = %s'
    cur.execute(sql, (b, a))
    con.commit()

    print("TRANSACTION SUCCESSFUL")
    print(">-------------------------------------------------------------------------------------<")
    main()

def withdraw_money():
    a = input("ENTER YOUR USER NAME:")
    b = int(input("ENTER AMOUNT TO WITHDRAW:"))
    cur = con.cursor()
    # Below is the code how to get current balance
    cur.execute("SELECT depo_amount FROM deposit WHERE user_name = %s", (a,))
    row = cur.fetchone()

    if not row:
        print("USER NOT FOUND.")
        print(">-------------------------------------------------------------------------------------<")
        main()
        return

    current_balance = row[0]

    if current_balance < b:
        print("INSUFFICIENT BALANCE!")
        print("DALLE TERE PE PAISE NHI HAI ITNE JAA PEHLE KAMA KE BS*K")
        print(">-------------------------------------------------------------------------------------<")
        main()
        return

    # FIX ORDER → amount first, username second
    sql = 'UPDATE deposit SET depo_amount = depo_amount - %s WHERE user_name = %s'
    cur.execute(sql, (b, a))
    con.commit()

    print("TRANSACTION SUCCESSFUL")
    print(">-------------------------------------------------------------------------------------<")
    main()

def total_money():
    a = input("ENTER YOUR USER NAME:")
    data = (a,)
    sql = "SELECT * FROM deposit WHERE user_name = %s"
    cur = con.cursor()
    cur.execute(sql, data)
    index = cur.fetchall()
    for i in index:
        table1 = [["TOTAL MONEY", i[1]]]
        print(tabulate(table1, tablefmt="grid"))
        print("AMOUNT FETCHED SUCCESSFULLY")
        print(">-------------------------------------------------------------------------------------<")
        main()

def main():
    print("""
    1. DEPOSIT MONEY
    2.WITHDRAW MONEY
    3.CHECK BALANCE
    4.EXIT   """)
    print("CHOOSE TASK...")
    choice = input("ENTER TASK NO.")
    print(">--------------------------------------<")

    if(choice=='1'):
        deposit_money()
    elif(choice=='2'):
        withdraw_money()
    elif(choice=='3'):
        total_money()
    elif(choice=='4'):
        exit()
    else:
        print("WRONG CHOICE")
        main()

def start():
    print("""
    1.NEW USER
    2.EXISTING USER
    3.EXIT""")
    print("CHOOSE TASK...")
    choice = input("ENTER YOUR TASK..")
    print(">--------------------------------------<")

    if(choice=='1'):
        signup()
    elif(choice=='2'):
        signin()
    elif(choice=='3'):
        exit()
    else:
        print("WRONG CHOICE...")
    start()

start()
