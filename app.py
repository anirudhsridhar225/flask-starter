from flask import jsonify
from flask_starter import create_app

app = create_app()


@app.route("/", methods=["GET"])
def greeting():
    return jsonify(message="Hello world")


if __name__ == "__main__":
    app.run(debug=True)
