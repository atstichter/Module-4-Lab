# created: 2025-09-19
# author: Aaron Stichter
# SDEV220 M04 Lab
# REST API


from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.db'
db = SQLAlchemy(app)


class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    book_name = db.Column(db.String(80), nullable=False)
    author = db.Column(db.String(50), nullable=False)
    publisher = db.Column(db.String(50), nullable=False)

def __repr__(self):
    return f'{self.book_name} - {self.author} - {self.id}'


# This block creates the database tables
with app.app_context():
    db.create_all()

# home page
@app.route('/')
def index():
    return "Hello!"

# get all books
@app.route('/books')
def get_books():
    books = Book.query.all()

    output = []
    for book in books:
        book_data = {"name" : book.book_name, "author" : book.author,
                     "publisher" : book.publisher, "id" : book.id}
        output.append(book_data)
    return {"books": output}

# get specific book
@app.route('/books/<id>')
def get_book(id):
    book = Book.query.get_or_404(id)
    return {"name": book.book_name, "author": book.author, "publisher": book.publisher}

# add drink
@app.route('/books', method=["POST"])
def add_book():
    book = Book(book_name=request.json['name'], author=request.json['author'])
    db.session.add(book)
    db.session.commit()
    return {"id": id}

# delete drink
@app.route('/drinks/<id>', method=["DELETE"])
def delete_book(id):
    book = Book.query.get(id)
    if book is None:
        return {"error": "id not found"}
    db.session.delete(book)
    db.session.commit()

    return {"success": "book created"}



if __name__ == '__main__':
    app.run(debug=True)