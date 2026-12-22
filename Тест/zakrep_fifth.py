from flask import *
import get_db
app = Flask('server')
app.secret_key = "secret"
@app.route("/")
def page():
           data=get_db.list_products()
           result=""
           for name, price, quality in data:
                      result+=f"<h1>Название: {name}</h1> <h2>Цена: {price}</h2> <h3>Кол-во: {quality}</h3>"
           return result
app.run(debug=True, port=5000, host="0.0.0.0")
