# Coffee Rating Application

A coffee voting application built using Python Flask, SQLite, HTML, CSS and JavaScript.

## Features

- Display six different coffee items.
- Vote for your favourite coffee.
- Real-time vote count updates.
- SQLite database stores votes permanently.
- Flask backend handles voting.
- Responsive design for mobile and desktop.
- Total community votes counter.

## Technologies

- Python
- Flask
- SQLite
- HTML5
- CSS3
- JavaScript

## Installation

1. Install Python 3.
2. Open the project folder in VS Code.
3. Create a virtual environment:

   py -3 -m venv .venv

4. Install dependencies:

   .venv\Scripts\python.exe -m pip install -r requirements.txt

5. Run the application:

   .venv\Scripts\python.exe app.py

6. Open your browser:

   http://127.0.0.1:5000

## Database

SQLite automatically creates instance/coffee.db.
Votes remain saved when the application is restarted.

## Project Structure

Coffee-Rating-Application/
|
|-- app.py
|-- requirements.txt
|-- README.md
|-- .gitignore
|
|-- templates/
|   |-- index.html
|
|-- static/
|   |-- style.css
|   |-- script.js
|
|-- instance/
    |-- coffee.db (created automatically)

## Author

Vishnuharan V S
