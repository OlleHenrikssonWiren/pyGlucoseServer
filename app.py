# app.py
# Requires FLASK and pydexcom
from flask import Flask, jsonify
from pydexcom import Dexcom
from dotenv import load_dotenv
import os
load_dotenv()

dexUsername = os.getenv("DEXCOM_USERNAME")
dexPassword = os.getenv("DEXCOM_PASSWORD")
dexRegion = os.getenv("REGION")
app = Flask(__name__)

dexcom = Dexcom(dexUsername, dexPassword, dexRegion)


def mgdl_to_mmol(mgdl):
    return round(mgdl / 18, 1)  # rounded to 1 decimal place

@app.route("/glucose")
def glucose():
    bg = dexcom.get_current_glucose_reading()
    return jsonify({
        "value_mmol": mgdl_to_mmol(bg.value),
        "value_mgdl": bg.value,
        "trend": bg.trend_description,
        "trend_value": bg.trend
    })

if __name__ == "__main__":
    app.run(port=5000)