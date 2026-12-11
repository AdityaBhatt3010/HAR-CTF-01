
from flask import Flask, request, make_response, render_template_string

app = Flask(__name__)

FLAG = "Adi{H@r_Fil3_An@lysls}"

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>HAR-CTF-01 | Search</title>
    <style>
        body {
            background: #10131a;
            color: #eee;
            font-family: Arial;
            max-width: 750px;
            margin: 100px auto;
            padding: 20px;
        }
        input {
            width: 75%;
            padding: 14px;
            background: #1c2230;
            color: white;
            border: 1px solid #64748b;
            border-radius: 7px;
        }
        button {
            padding: 14px;
            background: #b91c1c;
            color: white;
            border: 0;
            border-radius: 7px;
            cursor: pointer;
        }
        .result {
            margin-top: 30px;
            padding: 20px;
            background: #1c2230;
            border-radius: 8px;
        }
    </style>
</head>
<body>
    <h1>HAR-CTF-01</h1>
    <p>Search anything...</p>

    <form method="GET" action="/">
        <input
            type="text"
            name="q"
            placeholder="Enter your search query..."
        >
        <button type="submit">Search</button>
    </form>

    <div class="result">
        <h3>Search Results</h3>
        <div id="results">
            SEARCH_RESULT
        </div>
    </div>
</body>
</html>
"""

@app.route("/")
def index():
    query = request.args.get("q", "")

    # Intentionally vulnerable: reflected HTML injection.
    page = HTML.replace("SEARCH_RESULT", query)

    response = make_response(render_template_string(page))

    response.headers["X-Lab-Name"] = "HAR-CTF-01"
    response.headers["X-Lab-Mode"] = "Reflected-XSS-Lab"

    return response


@app.route("/flag")
def flag():
    return FLAG


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
