# Comprehensive Toll Data for Major Indian Routes

STATE_DISTRICTS = {
    "Tamil Nadu": ["Chennai", "Coimbatore", "Madurai", "Salem", "Trichy", "Hosur", "Vellore"],
    "Karnataka": ["Bangalore", "Mysore", "Hubli", "Mangalore", "Belgaum", "Tumakuru"],
    "Kerala": ["Kochi", "Thiruvananthapuram", "Kozhikode", "Thrissur", "Palakkad"],
    "Maharashtra": ["Mumbai", "Pune", "Nagpur", "Nashik", "Aurangabad", "Kolhapur"],
    "Delhi": ["New Delhi", "Dwarka", "Rohini", "South Delhi"],
    "Gujarat": ["Ahmedabad", "Surat", "Vadodara", "Rajkot", "Gandhinagar"],
    "Rajasthan": ["Jaipur", "Jodhpur", "Udaipur", "Ajmer", "Bikaner"],
    "Telangana": ["Hyderabad", "Warangal", "Nizamabad", "Khammam"],
    "Andhra Pradesh": ["Visakhapatnam", "Vijayawada", "Guntur", "Nellore", "Tirupati"]
}

# Standard Toll Charges (for Cars)
# Structured as: ((Start State, Start District), (End State, End District)) -> List of Routes
ROUTES = {
    # Tamil Nadu <-> Karnataka
    (("Tamil Nadu", "Chennai"), ("Karnataka", "Bangalore")): [
        {"route": "Chennai → Vellore → Bangalore (NH48)", "toll": 380, "distance": "350 km", "booths": 5},
        {"route": "Chennai → Chittoor → Bangalore (NH75)", "toll": 310, "distance": "330 km", "booths": 4}
    ],
    (("Tamil Nadu", "Coimbatore"), ("Karnataka", "Bangalore")): [
        {"route": "Coimbatore → Salem → Bangalore (NH44)", "toll": 420, "distance": "365 km", "booths": 6}
    ],
    (("Tamil Nadu", "Hosur"), ("Karnataka", "Bangalore")): [
        {"route": "Hosur → Bangalore (NH44)", "toll": 90, "distance": "40 km", "booths": 1}
    ],

    # Karnataka <-> Kerala
    (("Karnataka", "Bangalore"), ("Kerala", "Kochi")): [
        {"route": "Bangalore → Salem → Coimbatore → Kochi", "toll": 580, "distance": "530 km", "booths": 8},
        {"route": "Bangalore → Mysore → Kozhikode → Kochi", "toll": 450, "distance": "510 km", "booths": 6}
    ],
    (("Karnataka", "Bangalore"), ("Kerala", "Palakkad")): [
        {"route": "Bangalore → Salem → Palakkad", "toll": 390, "distance": "415 km", "booths": 5}
    ],

    # Maharashtra <-> Karnataka
    (("Maharashtra", "Mumbai"), ("Karnataka", "Bangalore")): [
        {"route": "Mumbai → Pune → Belgaum → Bangalore", "toll": 1250, "distance": "980 km", "booths": 12}
    ],
    (("Maharashtra", "Pune"), ("Karnataka", "Bangalore")): [
        {"route": "Pune → Kolhapur → Bangalore", "toll": 980, "distance": "840 km", "booths": 10}
    ],

    # Delhi <-> Rajasthan
    (("Delhi", "New Delhi"), ("Rajasthan", "Jaipur")): [
        {"route": "Delhi → Gurgaon → Jaipur (NH48)", "toll": 450, "distance": "280 km", "booths": 4},
        {"route": "Delhi-Mumbai Expressway (Phase 1)", "toll": 620, "distance": "250 km", "booths": 3}
    ],

    # Maharashtra <-> Gujarat
    (("Maharashtra", "Mumbai"), ("Gujarat", "Ahmedabad")): [
        {"route": "Mumbai → Surat → Ahmedabad (NH48)", "toll": 850, "distance": "525 km", "booths": 9}
    ],

    # Telangana <-> Karnataka
    (("Telangana", "Hyderabad"), ("Karnataka", "Bangalore")): [
        {"route": "Hyderabad → Kurnool → Bangalore (NH44)", "toll": 780, "distance": "570 km", "booths": 7}
    ]
}

VEHICLE_TYPES = {
    "Car/Jeep/Van": {"multiplier": 1.0, "icon": "car"},
    "LCV/Mini Bus": {"multiplier": 1.6, "icon": "truck"},
    "Bus/Truck": {"multiplier": 3.3, "icon": "bus"},
    "Heavy Vehicle": {"multiplier": 5.2, "icon": "anvil"}
}
