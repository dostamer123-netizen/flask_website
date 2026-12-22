from flask import * 
import get_db

app=Flask('server')
app.secret_key="secret"
@app.route("/")
def main_page():
           return render_template("about_me_page.html")
app.run(debug=True,port=5000,host="0.0.0.0")
