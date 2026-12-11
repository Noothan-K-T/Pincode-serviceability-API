
from flask import Flask, request, jsonify
from pathlib import Path
import pandas as pd

app = Flask(__name__)

# Load CSV from the same directory as this Python file
CSV_PATH = Path(__file__).resolve().parent / "p4_pincodes.csv"

df = pd.read_csv(CSV_PATH, dtype={"pincode": str})

# Clean CSV values
df["pincode"] = df["pincode"].str.strip()
df["serviceable"] = df["serviceable"].astype(str).str.strip().str.upper()
df["cod_allowed"] = df["cod_allowed"].astype(str).str.strip().str.upper()


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Pincode Serviceability API is running",
        "endpoint": "/serviceability?pincode=560034&cod_amount=1200"
    })


@app.route("/serviceability", methods=["GET"])
def check_serviceability():

    pincode = request.args.get("pincode", "").strip()
    cod_amount = request.args.get("cod_amount", "").strip()

    # Validate pincode
    if not pincode.isdigit() or len(pincode) != 6:
        return jsonify({
            "error": "Pincode must contain exactly 6 digits"
        }), 400

    # Validate COD amount
    try:
        amount = float(cod_amount)
        if amount < 0:
            raise ValueError
    except (ValueError, TypeError):
        return jsonify({
            "error": "cod_amount must be a non-negative number"
        }), 400

    # Find matching records
    records = df[df["pincode"] == pincode]

    if records.empty:
        return jsonify({
            "pincode": pincode,
            "serviceable": False,
            "cod_allowed": False,
            "reason": "Pincode not found"
        }), 404

    # Handle duplicate pincodes
    if len(records) > 1:
        return jsonify({
            "pincode": pincode,
            "serviceable": False,
            "cod_allowed": False,
            "reason": "Ambiguous pincode: duplicate records found"
        }), 409

    record = records.iloc[0]

    serviceable = record["serviceable"] == "Y"

    # Serviceability takes priority
    if not serviceable:
        return jsonify({
            "pincode": pincode,
            "city": record["city"],
            "serviceable": False,
            "cod_allowed": False,
            "reason": "Delivery is not available for this pincode"
        }), 200

    if record["cod_allowed"] != "Y":
        return jsonify({
            "pincode": pincode,
            "city": record["city"],
            "serviceable": True,
            "cod_allowed": False,
            "reason": "COD is not available for this pincode"
        }), 200

    # Handle missing COD limit
    if pd.isna(record["max_cod"]):
        return jsonify({
            "pincode": pincode,
            "city": record["city"],
            "serviceable": True,
            "cod_allowed": False,
            "reason": "COD limit is unavailable"
        }), 200

    max_cod = float(record["max_cod"])

    if amount <= max_cod:
        return jsonify({
            "pincode": pincode,
            "city": record["city"],
            "serviceable": True,
            "cod_allowed": True,
            "max_cod": max_cod,
            "reason": "Pincode is serviceable and COD is available"
        }), 200

    return jsonify({
        "pincode": pincode,
        "city": record["city"],
        "serviceable": True,
        "cod_allowed": False,
        "max_cod": max_cod,
        "reason": "COD amount exceeds the maximum allowed limit"
    }), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
