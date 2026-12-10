
from flask import Flask, render_template, request, jsonify
from autocomplete import AutocompleteEngine
import csv
import os

app = Flask(__name__)

engine = AutocompleteEngine()


# Load words from CSV file
def load_words():
    file_path = os.path.join("data", "words.csv")

    if not os.path.exists(file_path):
        print("words.csv not found!")
        return

    with open(file_path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            word = row["word"].strip()
            frequency = int(row["frequency"])
            engine.add_word(word, frequency)

    print("Words loaded successfully!")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/suggest", methods=["GET"])
def suggest():
    prefix = request.args.get("prefix", "").strip()
    user_id = request.args.get("user_id", "guest")

    suggestions = engine.get_suggestions(
        prefix,
        user_id,
        limit=5
    )

    return jsonify(suggestions)


@app.route("/history", methods=["GET"])
def history():
    user_id = request.args.get("user_id", "guest")

    return jsonify(
        engine.get_user_history(user_id)
    )


if __name__ == "__main__":
    load_words()
    app.run(debug=True)
