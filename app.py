from flask import Flask, render_template, request, jsonify
from airmail import call_claude

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():

    try:
        data = request.get_json()

        prompt = data.get("prompt", "").strip()

        if not prompt:
            return jsonify({
                "error": "Please enter an email request."
            }), 400

        print("User request:", prompt)

        result = call_claude(prompt)

        return jsonify(result)

    except Exception as e:

        print("ERROR:", e)

        return jsonify({
            "error": str(e)
        }), 500


if __name__ == "__main__":
    import webbrowser

    chrome = "C:/Program Files/Google/Chrome/Application/chrome.exe %s"

    webbrowser.get(chrome).open(
        "http://127.0.0.1:5000"
    )

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    
    )