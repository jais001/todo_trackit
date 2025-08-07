import secrets
from flask import render_template, redirect, url_for, session, Blueprint

from src.extensions import oauth, db
from src.models import User, Todo

user_blueprint = Blueprint("user_auth", __name__, template_folder="../../templates")


@user_blueprint.route("/")
def home():
    """Home Page
    """
    return render_template("login.html")


@user_blueprint.route("/login")
def login():
    """User login
    """
    nonce = secrets.token_urlsafe()
    session['nonce'] = nonce
    redirect_uri = url_for('user_auth.authorize', _external=True)
    return oauth.google.authorize_redirect(redirect_uri, nonce=nonce, prompt='select_account')


@user_blueprint.route("/authorize")
def authorize():
    """User Authorize
    """
    token = oauth.google.authorize_access_token()
    nonce = session.pop('nonce', None)
    user_info = oauth.google.parse_id_token(token, nonce=nonce)
    session["user"] = user_info

    user = User.query.filter_by(email=user_info["email"]).first()
    if not user:
        user = User(email=user_info["email"], name=user_info["name"])
        db.session.add(user)
        db.session.commit()

    return redirect(url_for("user_auth.dashboard"))


@user_blueprint.route("/dashboard")
def dashboard():
    """Dashboard
    """
    user_email = session.get("user", {}).get("email")
    if not user_email:
        return redirect(url_for("user_auth.home"))

    user = User.query.filter_by(email=user_email).first()
    todos = Todo.query.filter_by(user_id=user.id, completed=False).order_by(Todo.due_date).all()

    return render_template("dashboard.html", user=user, todos=todos)


@user_blueprint.route("/history")
def history():
    """Todo History"""
    user_email = session.get("user", {}).get("email")
    if not user_email:
        return redirect(url_for("user_auth.home"))

    user = User.query.filter_by(email=user_email).first()
    todos = Todo.query.filter_by(user_id=user.id, completed=True).order_by(Todo.due_date).all()
    return render_template("history.html", user=user, todos=todos)


@user_blueprint.route("/logout")
def logout():
    """Logout
    """
    session.pop("user", None)
    return redirect(url_for("user_auth.home"))
