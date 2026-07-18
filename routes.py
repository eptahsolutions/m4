from flask import Blueprint, request, jsonify
from data_store import DataStore

api_bp = Blueprint('api', __name__)
db = DataStore()

@api_bp.route('/locations', methods=['GET'])
def get_locations():
    """Retrieve all barber shop locations."""
    try:
        return jsonify({
            "status": "success",
            "data": db.get_locations()
        }), 200
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

@api_bp.route('/services', methods=['GET'])
def get_services():
    """Retrieve all service categories and items."""
    try:
        return jsonify({
            "status": "success",
            "data": db.get_services()
        }), 200
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

@api_bp.route('/book', methods=['POST'])
def book_appointment():
    """Create a new booking. Accepts JSON payload."""
    try:
        # Verify request content-type is JSON
        if not request.is_json:
            return jsonify({
                "status": "error",
                "message": "Content-Type must be application/json"
            }), 400

        data = request.get_json()

        # Helper mapping to accept both snake_case, camelCase and Capitalized formats
        location = data.get('location') or data.get('Location')
        service = data.get('service') or data.get('Service')
        date = data.get('date') or data.get('Date')
        time = data.get('time') or data.get('Time')
        name = data.get('name') or data.get('Name')
        phone = data.get('phone') or data.get('phone_number') or data.get('Phone') or data.get('Phone Number')
        email = data.get('email') or data.get('Email')

        # Check for missing fields
        missing_fields = []
        if not location: missing_fields.append("location")
        if not service: missing_fields.append("service")
        if not date: missing_fields.append("date")
        if not time: missing_fields.append("time")
        if not name: missing_fields.append("name")
        if not phone: missing_fields.append("phone")
        if not email: missing_fields.append("email")

        if missing_fields:
            return jsonify({
                "status": "error",
                "message": f"Missing required fields: {', '.join(missing_fields)}"
            }), 400

        # Validate email basic structure
        if '@' not in email or '.' not in email:
            return jsonify({
                "status": "error",
                "message": "Invalid email address format."
            }), 400

        # Validate location
        valid_locations = [loc['id'] for loc in db.get_locations()]
        if location not in valid_locations:
            # Also check by name
            location_names = [loc['name'].lower() for loc in db.get_locations()]
            if location.lower() not in location_names:
                return jsonify({
                    "status": "error",
                    "message": f"Invalid location: '{location}'. Must be one of: {', '.join(valid_locations)}"
                }), 400
            else:
                # Map name back to id
                for loc in db.get_locations():
                    if loc['name'].lower() == location.lower():
                        location = loc['id']
                        break

        # Validate service
        all_services = []
        for category in db.get_services():
            for item in category['items']:
                all_services.append(item['id'])
                all_services.append(item['name'].lower())

        if service.lower() not in all_services:
            return jsonify({
                "status": "error",
                "message": f"Invalid service: '{service}'."
            }), 400

        # Package booking data
        booking_payload = {
            "location": location,
            "service": service,
            "date": str(date).strip(),
            "time": str(time).strip(),
            "name": str(name).strip(),
            "phone": str(phone).strip(),
            "email": str(email).strip()
        }

        # Save to database
        saved_booking = db.add_booking(booking_payload)

        return jsonify({
            "status": "success",
            "message": "Booking created successfully",
            "data": saved_booking
        }), 201

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

@api_bp.route('/bookings', methods=['GET'])
def get_bookings():
    """Retrieve all current bookings (helper endpoint for verification)."""
    try:
        return jsonify({
            "status": "success",
            "data": db.get_bookings()
        }), 200
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500
