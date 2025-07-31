from flask import Blueprint, request, redirect, session, url_for
from src.extensions import db
from src.models import Todo, User


todo_blueprint = Blueprint('todo', __name__)


@todo_blueprint.route("/add", methods=["POST"])
def add_todo():
    """Add a Todo"""
    user_email = session.get("user", {}).get("email")
    if not user_email:
        return redirect(url_for("user_auth.home"))

    content = request.form["content"]
    due_date = request.form["due_date"]

    user = User.query.filter_by(email=user_email).first()
    if not user:
        return redirect(url_for("user_auth.logout"))

    todo = Todo(content=content, due_date=due_date, user_id=user.id)
    db.session.add(todo)
    db.session.commit()

    return redirect(url_for("user_auth.dashboard"))


@todo_blueprint.route("/complete/<int:todo_id>")
def complete_todo(todo_id):
    """Complete a Todo"""
    todo = Todo.query.get_or_404(todo_id)
    todo.completed = True
    db.session.commit()
    return redirect(url_for("user_auth.dashboard"))
