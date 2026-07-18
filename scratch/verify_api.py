import json
import sys
import os

# Add workspace to path so we can import app modules
sys.path.append(r'c:\Users\kandi\Desktop\my projects\barber')

from app import create_app

def run_tests():
    app = create_app()
    client = app.test_client()

    print("--- Testing GET / ---")
    res = client.get('/')
    print("Status:", res.status_code)
    print("Data:", res.get_json())
    assert res.status_code == 200

    print("\n--- Testing GET /api/locations ---")
    res = client.get('/api/locations')
    print("Status:", res.status_code)
    data = res.get_json()
    print("Locations returned:", len(data['data']))
    assert res.status_code == 200
    assert len(data['data']) == 3
    assert data['data'][0]['id'] == 'chaitanyapuri'

    print("\n--- Testing GET /api/services ---")
    res = client.get('/api/services')
    print("Status:", res.status_code)
    data = res.get_json()
    print("Categories returned:", len(data['data']))
    assert res.status_code == 200
    assert len(data['data']) > 0

    print("\n--- Testing POST /api/book (Success Case) ---")
    booking_payload = {
        "location": "chaitanyapuri",
        "service": "mens-haircut-no-wash",
        "date": "2026-07-20",
        "time": "14:30",
        "name": "Arjun Kumar",
        "phone": "+91 99999 88888",
        "email": "arjun@example.com"
    }
    res = client.post('/api/book', json=booking_payload)
    print("Status:", res.status_code)
    data = res.get_json()
    print("Response Data:", data)
    assert res.status_code == 201
    assert data['status'] == 'success'
    assert data['data']['id'].startswith('TRB-')

    print("\n--- Testing POST /api/book (Validation Failure - Missing Field) ---")
    bad_payload = {
        "location": "chaitanyapuri",
        "service": "mens-haircut-no-wash",
        "date": "2026-07-20",
        "time": "14:30",
        "phone": "+91 99999 88888"
    }
    res = client.post('/api/book', json=bad_payload)
    print("Status:", res.status_code)
    print("Response Data:", res.get_json())
    assert res.status_code == 400

    print("\n--- Testing POST /api/book (Validation Failure - Invalid Location) ---")
    bad_location_payload = {
        "location": "invalid-location",
        "service": "mens-haircut-no-wash",
        "date": "2026-07-20",
        "time": "14:30",
        "name": "Arjun Kumar",
        "phone": "+91 99999 88888",
        "email": "arjun@example.com"
    }
    res = client.post('/api/book', json=bad_location_payload)
    print("Status:", res.status_code)
    print("Response Data:", res.get_json())
    assert res.status_code == 400

    print("\n--- Testing GET /api/bookings (Verification) ---")
    res = client.get('/api/bookings')
    print("Status:", res.status_code)
    data = res.get_json()
    print("Bookings count:", len(data['data']))
    assert res.status_code == 200
    assert len(data['data']) == 1

    print("\nALL TESTS PASSED SUCCESSFULLY!")

if __name__ == '__main__':
    run_tests()
