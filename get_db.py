import sqlite3
def check_user(login,password):
           connect = sqlite3.connect("market.db")
           cursor = connect.cursor()
           cursor.execute("SELECT * FROM users WHERE login = ? AND password = ?",(login,password))
           users=cursor.fetchall()
           return users
def check_user1(login,password):
           connect = sqlite3.connect("accounts.db")
           cursor = connect.cursor()
           cursor.execute("SELECT * FROM Users WHERE login = ? AND password = ?",(login,password))
           users=cursor.fetchall()
           return users
def add_user(login,password):
           connect = sqlite3.connect("market.db")
           cursor = connect.cursor()
           cursor.execute("INSERT INTO users(login, password) VALUES(?,?)",(login,password))
           connect.commit()
def add_user1(login,password):
           connect = sqlite3.connect("accounts.db")
           cursor = connect.cursor()
           cursor.execute("INSERT INTO Users(login, password) VALUES(?,?)",(login,password))
           connect.commit()
def notes_add(name_note,desc_note,user_note):
           connect = sqlite3.connect("users.db")
           cursor = connect.cursor()
           cursor.execute("INSERT INTO notes(Name_note, Description_note,User_login) VALUES(?,?,?)",(name_note,desc_note,user_note))
           connect.commit()
def notes_add1(name_note,desc_note,user_note):
           connect = sqlite3.connect("accounts.db")
           cursor = connect.cursor()
           cursor.execute("INSERT INTO Tasks(Name_note, Description,user) VALUES(?,?,?)",(name_note,desc_note,user_note))
           connect.commit() 
def check_notes():
           connect = sqlite3.connect("users.db")
           cursor = connect.cursor()
           cursor.execute("SELECT Name_note,Description_note,User_login FROM notes")
           users=cursor.fetchall()
           return users
def check_list(id_name):
           connect = sqlite3.connect("market.db")
           cursor = connect.cursor()
           cursor.execute("SELECT name FROM categories WHERE id=?",(id_name,))
           users=cursor.fetchall()
           return users
def check_product():
           connect = sqlite3.connect("market.db")
           cursor = connect.cursor()
           cursor.execute("SELECT id,name,price,count,picture,category_id FROM products")
           users=cursor.fetchall()
           return users
def check_product_category():
           connect = sqlite3.connect("market.db")
           cursor = connect.cursor()
           cursor.execute("SELECT id,name FROM categories")
           users=cursor.fetchall()
           return users
def list_products(id_name):
           connect = sqlite3.connect("market.db")
           cursor = connect.cursor()
           cursor.execute("SELECT name,price,count,picture FROM products WHERE id=?",(id_name,))
           users=cursor.fetchall()
           return users
def check_id_user(login_users):
           connect = sqlite3.connect("market.db")
           cursor = connect.cursor()
           cursor.execute("SELECT id FROM users WHERE login=?",(login_users,))
           users=cursor.fetchall()
           return users
def add_order_user(id_users,quantity,id_name,total):
           connect = sqlite3.connect("market.db")
           cursor = connect.cursor()
           cursor.execute("INSERT INTO orders(user_id,product_id,quantity,total_price,status) VALUES (?,?,?,?,?)",(id_users,id_name,quantity,total,"Новый"))
           connect.commit()
def price_product(id_name):
           connect = sqlite3.connect("market.db")
           cursor = connect.cursor()
           cursor.execute("SELECT price FROM products WHERE id=?",(id_name,))
           user=cursor.fetchall()
           users=0
           for i in user[0]:
                      users=i
           return users
        
