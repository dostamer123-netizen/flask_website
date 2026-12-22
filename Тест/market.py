from flask import * 
import get_db

app=Flask('server')
app.secret_key = "123"
@app.route("/")
def _page():
            return redirect('/login')
@app.route("/login", methods = ["GET", "POST"])
def login_page():
    if request.method == "POST":
        login = request.form.get("login")
        password = request.form.get("password")
        if get_db.check_user(login, password) != []:
            session["username"] = login
            session["isLogin"] = True
            return redirect('/market')
        else:
            session["isLogin"] = False
            return render_template("login_market.html")

    return render_template("login_market.html")
@app.route("/register", methods = ["GET", "POST"])
def register_page():
    if(request.method == "POST"):
        login = request.form.get("login")
        password = request.form.get("password")
        if(get_db.check_user(login,password) == []):
            get_db.add_user(login,password)
            return redirect('/login')
        else:
            return redirect('/login')
    else:
        return render_template("register_market.html")
@app.route("/market", methods = ["GET","POST"])
def static_page():
           if not  session.get("isLogin"):
                      return redirect('/login')
           else:
                      product = get_db.check_product()
                      category = get_db.check_product_category()
                      return render_template("market.html", categories=category,products=product)
@app.route("/podrobnee", methods = ["GET","POST"])
def podrob_page():
    if request.method == "POST":
        id_name = request.form.get("id_name")
        session["id_name"] = id_name
    return redirect('/market/podrobnee')
@app.route("/market/podrobnee", methods = ["GET","POST"])
def podrob_market_page():
    id_name=session.get("id_name")
    product=get_db.list_products(id_name)
    category=get_db.check_list(id_name)
    return render_template("market_descript.html",products=product,categories=category,)

@app.route("/add_to_cart", methods = ["GET","POST"])
def add_page():
    if request.method == "POST":
        quantitys = request.form.get("quantity")
        quantity=int(quantitys)
        session["quantity"] = quantity
        
        
    return redirect("/market/add_to_cart")
@app.route("/market/add_to_cart", methods = ["GET","POST"])
def add_card_page():
    id_name=session.get("id_name")
    quantity=session.get("quantity")
    product=get_db.list_products(id_name)
    category=get_db.check_list(id_name)
    return render_template("card.html",products=product,categories=category,quantitys=quantity,)
@app.route("/checkout", methods = ["GET","POST"])
def add_product_page():
    if request.method == "POST":
        quantitys = session.get("quantity")
        quantity=int(quantitys)
        id_users=get_db.check_id_user(session.get("username"))
        id_user=0
        for i in id_users[0]:
                   id_user=i
        id_name=session.get("id_name")
        price=get_db.price_product(id_name)
        total=quantity*price
        quantityes=str(quantity)
        get_db.add_order_user(id_user,quantityes,id_name,total)
    return redirect('/market')
@app.route("/cancel_cart", methods = ["GET","POST"])
def cancel_product_page():
           if request.method == "POST":
                      return redirect('/market')
           return redirect('/market')
@app.route("/logout", methods = ["GET","POST"])
def logout_page():
           if request.method == "POST":
                      session.clear()
                      return redirect('/login')
           return redirect('/login')
app.run(debug=True,port=5000,host="0.0.0.0")
