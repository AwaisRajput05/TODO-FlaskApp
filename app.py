from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
db = SQLAlchemy(app)

class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    desc = db.Column(db.String(500), nullable=False)
    date_created = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"{self.id} - {self.title}"

@app.route("/" , methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        print("This is post request")
        title = request.form['title']
        desc = request.form['desc']
        todo = Todo(title=title, desc=desc)
        db.session.add(todo)
        db.session.commit()
    # todo = Todo(title="First Task", desc="This is my first task")
    # db.session.add(todo)
    # db.session.commit()
    allTodo = Todo.query.all()
    return render_template('index.html' , allTodo=allTodo)
    #return render_template("index.html")
@app.route("/update/<int:id>", methods=['GET', 'POST'])
def update(id):
    todo = Todo.query.get_or_404(id)
    if request.method == 'POST':
        todo.title = request.form['title']
        todo.desc = request.form['desc']
        db.session.commit()
        return redirect("/")
    return render_template('update.html', todo=todo)

@app.route("/delete/<int:id>")
def delete(id):
    todo = Todo.query.get_or_404(id)
    db.session.delete(todo)
    db.session.commit()
    return redirect("/")

@app.route("/products")
def products():
    return "this is my products page"

if __name__ == "__main__":
    with app.app_context():
        db.create_all()   # yahan database tables ban jaenge
    app.run(debug=True)

