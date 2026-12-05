
from flask import Flask, request, jsonify, send_from_directory
from route_algorithm import find_safe_routes
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# Open the dashboard
@app.route("/")
def home():
    return send_from_directory(BASE_DIR, "dashboard.html")


# Receive information and calculate evacuation route
@app.route("/api/evacuate", methods=["POST"])
def evacuate():

    data = request.get_json()

    
    dangerous_rooms = data.get("dangerous_rooms", [])

    valid_rooms = {
        "ROOM_1", "ROOM_2", "ROOM_3", "ROOM_4"
    }

    

    if not isinstance(dangerous_rooms, list) or not all(
        room in valid_rooms for room in dangerous_rooms
    ):
        return jsonify({"error": "Invalid fire room information"}), 400

    routes, leds = find_safe_routes(dangerous_rooms)

    
    return jsonify({
        "success": bool(routes),
        "message": "Evacuation routes calculated." if routes else "No safe evacuation routes available.",
        "routes": routes,
        "leds": sorted(leds)
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
