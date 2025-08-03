from flask import Flask, jsonify, request
import os
import json

app = Flask(__name__)

data_file = "books.json"

def load_books():
    if not os.path.exists(data_file):
        return []
    with open(data_file, "r") as books:
        return json.load(books)

def save_book(new_book):
    with open(data_file, "w") as books:
        json.dump(new_book, books, ensure_ascii=False, indent=4)

@app.route("/")
def home():
    return "მოგესალმებით თქვენს პერსონალურ ბიბლიოთეკაში!📚 ეს ვებსაიტი საშუალებას გაძლევთ მოაწესრიგოთ და მართოთ თქვენი წიგნების კოლექცია მარტივად და კომფორტულად. 🔎 წიგნების სანახავად გადადით: /books 📖 კონკრეტული წიგნის დეტალებისთვის გადადით: /books/<book_id> ➕ ახალი წიგნის დასამატებლად გადადით: /add ✏️ წიგნის ჩასასწორებლად გადადით: /edit/<book_id> 🗑️ წიგნის წასაშლელად გადადით: /delete/<book_id> იმისთვის რომ იხილოთ წიგნები სტატუსის მიხედვით გადადით /status/<status> იმისთვის რომ იხილოთ კონკრეტული მწერლის წიგნები გადადით /authors/<author_name>"

@app.route("/books")
def all_books():
    books = load_books()
    if not books:
        return jsonify({"message": "წიგნები არ არსებობს"}), 404
    return jsonify(books), 200

@app.route("/books/<int:book_id>")
def detailed_book(book_id):
    books = load_books()
    for book in books:
        if book['id'] == book_id:
            return jsonify(book), 200
    return jsonify({"ერორი": "წიგნი არ მოიძებნა"}), 404

@app.route("/add", methods=['POST'])
def add_book():
    data = request.get_json()
    books = load_books()
    new_book = {
        "id": len(books) + 1,
        "title": data.get("title"),
        "author": data.get("author"),
        "rate": data.get("rate"),
        "status": data.get("status")
    }
    books.append(new_book)
    save_book(books)
    return jsonify(new_book, {"message": "წიგნი წარმატებით დაემატა!:)"}), 200

@app.route("/edit/<int:book_id>", methods=["PUT"])
def edit_book(book_id):
    books = load_books()
    update_data = request.json
    for book in books:
        if book['id'] == book_id:
            book['title'] = update_data['title']
            book['author'] = update_data['author']
            book['rate'] = update_data['rate']
            book['status'] = update_data['status']
            save_book(books)
            return jsonify(book, {"message": "წიგნი წარმატებით დარედაქტირდა!:)"}), 200
    return jsonify({"ერორი": "თქვენს მიერ არჩეული წიგნი არ მოიძებნა!"}), 404

@app.route("/delete/<int:book_id>", methods=['DELETE'])
def delete_book(book_id):
    books = load_books()
    for book in books:
        if book['id'] == book_id:
            books.remove(book)
            save_book(books)
            return jsonify({"comment": "წიგნი წარმატებით წაიშალა!:)"}), 200
    return jsonify({"ერორი": "თქვენს მიერ არჩეული წიგნი არ მოიძებნა!"}), 404

@app.route("/status/<status>")
def status_filter(status):
    books = load_books()
    matching_books = []

    for book in books:
        if book["status"] == status:
            matching_books.append(book)

    if matching_books:
        return jsonify(matching_books), 200

    return jsonify({"ერორი": "არასწორი სტატუსი შეიყვანეთ!"}), 404

@app.route("/authors/<author_name>")
def authors_books(author_name):
    books = load_books()
    authors_books = []
    for book in books:
        if book["author"] == author_name:
            authors_books.append(book)

    if authors_books:
        return jsonify(authors_books), 200
    return jsonify({"comment": "ამ ავტორის წიგნები ბიბლიოთეკაში არ მოიძებნება! :("}), 404

app.run(debug=True)





