
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

print("Library Book Tracker Started Successfully!")

# Store books temporarily
books = []

# Display all books and add new books
@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        book_id = len(books) + 1
        title = request.form.get("title")
        author = request.form.get("author")

        book = {
            "id": book_id,
            "title": title,
            "author": author,
            "status": "Available"
        }

        books.append(book)
        print("New book added:", title)
        return redirect("/")

    return render_template("index.html", books=books,total_books=len(books))


# Issue a book
@app.route("/issue/<int:book_id>")
def issue_book(book_id):

    for book in books:
        if book["id"] == book_id:
            if book["status"] == "Available":
                book["status"] = "Issued"
            break

    return redirect("/")


# Return a book
@app.route("/return/<int:book_id>")
def return_book(book_id):

    for book in books:
        if book["id"] == book_id:
            if book["status"] == "Issued":
                book["status"] = "Available"
            break

    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
