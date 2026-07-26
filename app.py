from flask import Flask, request, jsonify

app = Flask(__name__)

@app.post("/proration")
def proration():
    data = request.get_json(force=True)

    try:
        old_price = float(data["old_price"])
        new_price = float(data["new_price"])
        days_remaining = float(data["days_remaining"])
        days_in_actual_month = float(data["days_in_actual_month"])
        spec = str(data["spec"]).strip()

        difference = new_price - old_price

        if spec == "v1":
            charge = difference * days_remaining / 30.0
        elif spec == "v2":
            charge = difference * days_remaining / days_in_actual_month
        else:
            return jsonify({"error": "invalid spec"}), 400

        return jsonify({"charge": charge})

    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.get("/")
def home():
    return "OK"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
