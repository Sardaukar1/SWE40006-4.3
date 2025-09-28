from flask import Flask
import os
import socket
import random

app = Flask(__name__)

# Some sample names
prefixes = ["Tony", "Joey", "Farooq", "Tooti", "Skinny", "FlatMan", "Paulie", "Tommy", "Sam", "Georgie", "Vito", "Angelo", "Luca", "Russo"]
suffixes = ["Tiger", "", "Gabagool", "No-Problem", "Two-Times", "TwoFace", "Mad Dog", "Forget-About-It", "The Hat", "Where's the Scallop"]

@app.route("/")
def generate_name():
    name = f"{random.choice(prefixes)} {random.choice(suffixes)}"
    html = f"""
    <h2>Your Random Name Generator</h2>
    <p><b>Generated Name:</b> {name}</p>
    <p>Refresh the page to get a new one!</p>
    """
    return html

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
