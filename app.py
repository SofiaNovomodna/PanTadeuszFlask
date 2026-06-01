from flask import Flask, render_template, abort

app = Flask(__name__)

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/<book_id>')
def show_book(book_id):
    return render_template(f"{book_id}.html")

if __name__ == '__main__':
    app.run()



