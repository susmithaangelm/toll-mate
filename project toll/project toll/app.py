from flask import Flask, render_template, request, jsonify
from data import STATE_DISTRICTS, ROUTES, VEHICLE_TYPES

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = []
    selected_data = {
        "start_state": "Tamil Nadu",
        "start_district": "Chennai",
        "end_state": "Karnataka",
        "end_district": "Bangalore",
        "vehicle": "Car/Jeep/Van"
    }

    if request.method == "POST":
        start_state = request.form.get("start_state")
        start_district = request.form.get("start_district")
        end_state = request.form.get("end_state")
        end_district = request.form.get("end_district")
        vehicle = request.form.get("vehicle")

        selected_data = {
            "start_state": start_state,
            "start_district": start_district,
            "end_state": end_state,
            "end_district": end_district,
            "vehicle": vehicle
        }

        # Lookup route
        route_key = ((start_state, start_district), (end_state, end_district))
        # Also check reverse route if not found (assuming symmetrical tolls for simplicity, 
        # though in reality they might differ slightly)
        found_routes = ROUTES.get(route_key)
        
        # If not found, check reverse
        is_reverse = False
        if not found_routes:
            reverse_key = ((end_state, end_district), (start_state, start_district))
            found_routes = ROUTES.get(reverse_key)
            is_reverse = True

        if found_routes:
            multiplier = VEHICLE_TYPES.get(vehicle, {}).get("multiplier", 1.0)
            
            # Calculate adjusted tolls and mark best
            processed_routes = []
            for r in found_routes:
                new_route = r.copy()
                # If reverse, flip the name
                if is_reverse:
                    parts = new_route["route"].split("→")
                    new_route["route"] = " → ".join(reversed([p.strip() for p in parts]))
                
                new_route["raw_toll"] = r["toll"]
                new_route["toll"] = int(r["toll"] * multiplier)
                processed_routes.append(new_route)

            # Find cheapest
            best = min(processed_routes, key=lambda x: x["toll"])
            for r in processed_routes:
                r["best"] = (r == best)
            
            result = processed_routes
        else:
            result = [{"route": "No standard routes found in database", "toll": "-", "distance": "N/A", "booths": "-"}]

    return render_template("index.html", 
                           states=sorted(STATE_DISTRICTS.keys()), 
                           state_districts=STATE_DISTRICTS,
                           vehicles=VEHICLE_TYPES,
                           result=result,
                           selected=selected_data)

if __name__ == "__main__":
    app.run(debug=True)