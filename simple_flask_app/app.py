from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Multiplication Table</title>
</head>
<body>
    <h1>Multiplication Table Generator</h1>
    <form method="POST">
        <label>Enter a number:</label>
        <input type="number" name="number" required>
        <button type="submit">Generate</button>
    </form>

    {% if table %}
        <h2>Table for {{ number }}</h2>
        <ul>
        {% for row in table %}
            <li>{{ row }}</li>
        {% endfor %}
        </ul>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    table = None
    number = None
    if request.method == "POST":
        try:
            number = int(request.form["number"])
            table = [f"{number} x {i} = {number*i}" for i in range(1, 11)]
        except ValueError:
            table = ["Please enter a valid number."]
    return render_template_string(HTML, table=table, number=number)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

