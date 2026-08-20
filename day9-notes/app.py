from flask import Flask, request, jsonify
# Create a Flask application and an in-memory dictionary to store books using integer IDs.
app = Flask(__name__)
books = {}
# Create a GET /books endpoint that returns all books from the in-memory dictionary as JSON.
@app.route('/books', methods=['GET'])
def get_books():
    return jsonify(list(books.values()))
# Create a POST /books endpoint that reads a title and author from the JSON request,
# assigns a new unique integer ID, stores the book in the in-memory dictionary,
# and returns the newly created book as JSON with a 201 status code.
@app.route('/books', methods=['POST'])
def create_book():
    data = request.get_json()
    if not data or 'title' not in data or 'author' not in data:
        return jsonify({'error': 'Invalid input'}), 400
    book_id = len(books) + 1
    book = {
        'id': book_id,
        'title': data['title'],
        'author': data['author']
    }
    books[book_id] = book
    return jsonify(book), 201
# Create a PUT /books/<id> endpoint that finds a book by its integer ID,
# updates its title and author using values from the JSON request,
# returns the updated book as JSON,
# and returns a 404 error if the book ID does not exist.
@app.route('/books/<int:book_id>', methods=['PUT'])
def update_book(book_id):
    if book_id not in books:
        return jsonify({'error': 'Book not found'}), 404
    data = request.get_json()
    if not data or 'title' not in data or 'author' not in data:
        return jsonify({'error': 'Invalid input'}), 400
    books[book_id]['title'] = data['title']
    books[book_id]['author'] = data['author']
    return jsonify(books[book_id])

# Create a DELETE /books/<id> endpoint that finds a book by its integer ID,
# deletes the book from the in-memory dictionary,
# returns a success JSON response when the book exists,
# and returns a 404 error when the book ID does not exist.
@app.route('/books/<int:book_id>', methods=['DELETE'])
def delete_book(book_id):
    if book_id not in books:
        return jsonify({'error': 'Book not found'}), 404
    del books[book_id]
    return jsonify({'message': 'Book deleted successfully'})
# Start the Flask development server when this Python file is run directly.
if __name__ == '__main__':
    app.run(debug=True)