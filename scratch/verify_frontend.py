import sys
sys.path.append(r'c:\Users\kandi\Desktop\my projects\barber')

from app import create_app

def test_frontend():
    app = create_app()
    client = app.test_client()

    print("--- Testing GET / (Frontend Page) ---")
    res = client.get('/')
    print("Status:", res.status_code)
    html = res.data.decode('utf-8')
    print("Contains 'THE RETRO BARBER':", "THE RETRO BARBER" in html)
    assert res.status_code == 200
    assert "THE RETRO BARBER" in html

    print("\n--- Testing GET /static/css/styles.css ---")
    res = client.get('/static/css/styles.css')
    print("Status:", res.status_code)
    assert res.status_code == 200
    assert "Cinzel" in res.data.decode('utf-8')

    print("\n--- Testing GET /static/js/app.js ---")
    res = client.get('/static/js/app.js')
    print("Status:", res.status_code)
    assert res.status_code == 200
    assert "fetchServices" in res.data.decode('utf-8')

    print("\nFRONTEND VERIFICATION TESTS PASSED SUCCESSFULLY!")

if __name__ == '__main__':
    test_frontend()
