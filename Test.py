import sqlite3
import get_db
connect = sqlite3.connect("market.db")
cursor = connect.cursor()
cursor.execute("SELECT orders.id AS order_id, users.login, products.name AS product_name, orders.quantity, orders.total_price, orders.status FROM orders JOIN users ON orders.user_id = users.id JOIN products ON orders.product_id = products.id;")
data=cursor.fetchall()
print(data)

##    category VARCHAR(20) NOT NULL,
##    CONSTRAINT chk_category CHECK (category IN ('Телефоны', 'Часы','Ноутбуки','TV','Наушники','Колонки','Айпады'))



##connect.commit()
##data = get_db.check_product()

                      
