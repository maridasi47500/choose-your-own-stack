from flask import Flask, render_template, request, session
import os
from yourappdb import query_db, get_db
from flask import g

app = Flask(__name__)
app.secret_key="any string"
def init_db():
    with app.app_context():
        db = get_db()
        with app.open_resource('schema.sql', mode='r') as f:
            db.cursor().executescript(f.read())
        db.commit()
init_db()

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

@app.route("/")
def hello_world():
    user = query_db('select * from contacts')
    the_username = "anonyme"
    one_user = query_db('select * from contacts where first_name = ?',
                [the_username], one=True)
    return render_template("hey.html", users=user, one_user=one_user, the_title="my title")
@app.route("/add_one_country", methods=["GET","POST"])
def add_one_country():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        one_user = query_db("insert into country (name) values (:name)",hey)
        user = query_db('select * from country')

        return render_template("countryform.html", countrys=user, one_user=one_user, the_title="add new country")


    user = query_db('select * from country')
    one_user = query_db("select * from country limit 1", one=True)
    return render_template("countryform.html", countrys=user, one_user=one_user, the_title="add new country")

@app.route("/add_one_user", methods=["GET","POST"])
def add_one_user():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslescountry= query_db("select * from country")

        one_user = query_db("insert into user (username,email,password,country_id) values (:username,:email,:password,:country_id)",hey)
        user = query_db('select * from user')

        last_user = query_db("select * from user where email = ? and password = ?",[hey["email"], hey["password"]], one=True)
        session["current_user_id"]=last_user["id"]
        for x in ['username','email','password','country_id']:
            session[x]=hey[x]


        return render_template("userform.html", users=user, one_user=one_user, the_title="add new user", touslescountry=touslescountry)


    touslescountry= query_db("select * from country")

    user = query_db('select * from user')
    one_user = query_db("select * from user limit 1", one=True)
    return render_template("userform.html", users=user, one_user=one_user, the_title="add new user", touslescountry=touslescountry)


@app.route("/user_sign_out", methods=["GET","POST"])
def user_sign_out():
    if request.method == 'POST':
        session["current_user_id"]=""
        for x in ['username','email','password','country_id']:
            session[x]=""
        return redirect("/")


@app.route("/user_log_in", methods=["GET","POST"])
def user_login():
    if request.method == 'POST':
        hey=request.form
        last_user = query_db("select * from user where email = ? and password = ?",[hey["email"], hey["password"]], one=True)
        try:
            session["current_user_id"]=last_user["id"]
            for x in ['username','email','password','country_id']:
                session[x]=hey[x]
        except:
            return render_template("userlogin.html")
    return render_template("userlogin.html")
@app.route("/add_one_database", methods=["GET","POST"])
def add_one_database():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        one_user = query_db("insert into database (name) values (:name)",hey)
        user = query_db('select * from database')

        return render_template("databaseform.html", databases=user, one_user=one_user, the_title="add new database")


    user = query_db('select * from database')
    one_user = query_db("select * from database limit 1", one=True)
    return render_template("databaseform.html", databases=user, one_user=one_user, the_title="add new database")

@app.route("/add_one_frontend", methods=["GET","POST"])
def add_one_frontend():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        one_user = query_db("insert into frontend (name) values (:name)",hey)
        user = query_db('select * from frontend')

        return render_template("frontendform.html", frontends=user, one_user=one_user, the_title="add new frontend")


    user = query_db('select * from frontend')
    one_user = query_db("select * from frontend limit 1", one=True)
    return render_template("frontendform.html", frontends=user, one_user=one_user, the_title="add new frontend")

@app.route("/add_one_backend", methods=["GET","POST"])
def add_one_backend():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        one_user = query_db("insert into backend (name) values (:name)",hey)
        user = query_db('select * from backend')

        return render_template("backendform.html", backends=user, one_user=one_user, the_title="add new backend")


    user = query_db('select * from backend')
    one_user = query_db("select * from backend limit 1", one=True)
    return render_template("backendform.html", backends=user, one_user=one_user, the_title="add new backend")

@app.route("/add_one_stack", methods=["GET","POST"])
def add_one_stack():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesdatabase= query_db("select * from database")

        touslesfrontend= query_db("select * from frontend")

        touslesbackend= query_db("select * from backend")

        one_user = query_db("insert into stack (database_id,frontend_id,backend_id) values (:database_id,:frontend_id,:backend_id)",hey)
        user = query_db('select * from stack')

        return render_template("stackform.html", stacks=user, one_user=one_user, the_title="add new stack", touslesdatabase=touslesdatabase, touslesfrontend=touslesfrontend, touslesbackend=touslesbackend)


    touslesdatabase= query_db("select * from database")

    touslesfrontend= query_db("select * from frontend")

    touslesbackend= query_db("select * from backend")

    user = query_db('select * from stack')
    one_user = query_db("select * from stack limit 1", one=True)
    return render_template("stackform.html", stacks=user, one_user=one_user, the_title="add new stack", touslesdatabase=touslesdatabase, touslesfrontend=touslesfrontend, touslesbackend=touslesbackend)

@app.route("/add_one_posting_style", methods=["GET","POST"])
def add_one_posting_style():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        one_user = query_db("insert into posting_style (name) values (:name)",hey)
        user = query_db('select * from posting_style')

        return render_template("posting_styleform.html", posting_styles=user, one_user=one_user, the_title="add new posting_style")


    user = query_db('select * from posting_style')
    one_user = query_db("select * from posting_style limit 1", one=True)
    return render_template("posting_styleform.html", posting_styles=user, one_user=one_user, the_title="add new posting_style")

@app.route("/add_one_transport", methods=["GET","POST"])
def add_one_transport():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        one_user = query_db("insert into transport (name) values (:name)",hey)
        user = query_db('select * from transport')

        return render_template("transportform.html", transports=user, one_user=one_user, the_title="add new transport")


    user = query_db('select * from transport')
    one_user = query_db("select * from transport limit 1", one=True)
    return render_template("transportform.html", transports=user, one_user=one_user, the_title="add new transport")

@app.route("/add_one_interests", methods=["GET","POST"])
def add_one_interests():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        one_user = query_db("insert into interests (name) values (:name)",hey)
        user = query_db('select * from interests')

        return render_template("interestsform.html", interestss=user, one_user=one_user, the_title="add new interests")


    user = query_db('select * from interests')
    one_user = query_db("select * from interests limit 1", one=True)
    return render_template("interestsform.html", interestss=user, one_user=one_user, the_title="add new interests")

@app.route("/add_one_mock_gps", methods=["GET","POST"])
def add_one_mock_gps():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        one_user = query_db("insert into mock_gps (lat,lon,place_name,begin_time,end_time,avatar:pic) values (:lat,:lon,:place_name,:begin_time,:end_time,:avatar:pic)",hey)
        user = query_db('select * from mock_gps')

        return render_template("mock_gpsform.html", mock_gpss=user, one_user=one_user, the_title="add new mock_gps")


    user = query_db('select * from mock_gps')
    one_user = query_db("select * from mock_gps limit 1", one=True)
    return render_template("mock_gpsform.html", mock_gpss=user, one_user=one_user, the_title="add new mock_gps")

@app.route("/add_one_post", methods=["GET","POST"])
def add_one_post():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesuser= query_db("select * from user")

        touslesstack= query_db("select * from stack")

        one_user = query_db("insert into post (user_id,stack_id,content) values (:user_id,:stack_id,:content)",hey)
        user = query_db('select * from post')

        return render_template("postform.html", posts=user, one_user=one_user, the_title="add new post", touslesuser=touslesuser, touslesstack=touslesstack)


    touslesuser= query_db("select * from user")

    touslesstack= query_db("select * from stack")

    user = query_db('select * from post')
    one_user = query_db("select * from post limit 1", one=True)
    return render_template("postform.html", posts=user, one_user=one_user, the_title="add new post", touslesuser=touslesuser, touslesstack=touslesstack)

@app.route("/add_one_userhasinterests", methods=["GET","POST"])
def add_one_userhasinterests():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesinterest= query_db("select * from interest")

        touslesuser= query_db("select * from user")

        one_user = query_db("insert into userhasinterests (interest_id,user_id) values (:interest_id,:user_id)",hey)
        user = query_db('select * from userhasinterests')

        return render_template("userhasinterestsform.html", userhasinterestss=user, one_user=one_user, the_title="add new userhasinterests", touslesinterest=touslesinterest, touslesuser=touslesuser)


    touslesinterest= query_db("select * from interest")

    touslesuser= query_db("select * from user")

    user = query_db('select * from userhasinterests')
    one_user = query_db("select * from userhasinterests limit 1", one=True)
    return render_template("userhasinterestsform.html", userhasinterestss=user, one_user=one_user, the_title="add new userhasinterests", touslesinterest=touslesinterest, touslesuser=touslesuser)

@app.route("/add_one_userhastransports", methods=["GET","POST"])
def add_one_userhastransports():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslestransport= query_db("select * from transport")

        touslesuser= query_db("select * from user")

        one_user = query_db("insert into userhastransports (transport_id,user_id) values (:transport_id,:user_id)",hey)
        user = query_db('select * from userhastransports')

        return render_template("userhastransportsform.html", userhastransportss=user, one_user=one_user, the_title="add new userhastransports", touslestransport=touslestransport, touslesuser=touslesuser)


    touslestransport= query_db("select * from transport")

    touslesuser= query_db("select * from user")

    user = query_db('select * from userhastransports')
    one_user = query_db("select * from userhastransports limit 1", one=True)
    return render_template("userhastransportsform.html", userhastransportss=user, one_user=one_user, the_title="add new userhastransports", touslestransport=touslestransport, touslesuser=touslesuser)

@app.route("/add_one_userhaspostingstyle", methods=["GET","POST"])
def add_one_userhaspostingstyle():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesposting_style= query_db("select * from posting_style")

        touslesuser= query_db("select * from user")

        one_user = query_db("insert into userhaspostingstyle (posting_style_id,user_id) values (:posting_style_id,:user_id)",hey)
        user = query_db('select * from userhaspostingstyle')

        return render_template("userhaspostingstyleform.html", userhaspostingstyles=user, one_user=one_user, the_title="add new userhaspostingstyle", touslesposting_style=touslesposting_style, touslesuser=touslesuser)


    touslesposting_style= query_db("select * from posting_style")

    touslesuser= query_db("select * from user")

    user = query_db('select * from userhaspostingstyle')
    one_user = query_db("select * from userhaspostingstyle limit 1", one=True)
    return render_template("userhaspostingstyleform.html", userhaspostingstyles=user, one_user=one_user, the_title="add new userhaspostingstyle", touslesposting_style=touslesposting_style, touslesuser=touslesuser)

