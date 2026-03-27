from flask import Flask , request , redirect , url_for , session , Response, render_template

app = Flask(__name__)
@app.route("/")
def home():
    return render_template('home.html')

@app.route("/about")
def aboutus():
    return render_template("about.html")

@app.route("/contact")
def contactus():
    return render_template('contact.html')

@app.route("/product")
def products():
    return render_template('product.html')

@app.route("/service")
def services():
    return render_template('services.html')

@app.route("/login")
def login():
    return render_template('login.html')

@app.route("/register")
def register():
    return render_template('register.html')
# app.secret_key ="supersecret"

# #homepage
# @app.route("/", method =["GET", "POST"])
# def login():
#     if request.method == "POST":
#         username = request.form.get("username")
#         password = request.form.get("password")

#         if username == "admin" and password == "123":
#             session["user"] = username # store in session
#             return redirect(url_for("welcom"))
#         else:
#             return Response("In-valid credential. Try again", mimetype="text/plain")
#     return'''
#             <h2>Login Page</h2>
#             <form method="POST>
#             username: <input type="text" name="username"><br>
#             password: <input type="text" name="password"><br>
#             <input type="submit" value="Login">
#             </form>
#         '''

# #welcome page
# @app.route("/welcome")
# def welcome():
#     if "user" in session:
#         return f'''
#             <h2>welcome, {session["user"]}!</h2>
#             <a href={url_for('logout')}>Logout</a>
#          '''
#     return redirect(url_for("login"))   

# #logout page

# @app.route("/logout")
# def logout():
#     session.pop("user", None)
#     return redirect(url_for("login"))
app.run(debug=True)