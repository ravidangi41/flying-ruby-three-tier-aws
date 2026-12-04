import json, os, time
from flask import Flask, jsonify, request, send_from_directory
import pymysql
from pymysql.cursors import DictCursor

BASE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE, 'db.json'), encoding='utf-8') as f:
    DB = json.load(f)
app = Flask(__name__, static_folder='frontend', static_url_path='')

def connect():
    return pymysql.connect(host=DB['hostname'], user=DB['user'], password=DB['password'],
        database=DB['database'], port=int(DB['port']), connect_timeout=8,
        cursorclass=DictCursor, autocommit=True, ssl={'check_hostname': False})

def ensure_schema():
    last = None
    for _ in range(30):
        try:
            with connect() as conn:
                with conn.cursor() as cur:
                    cur.execute('''CREATE TABLE IF NOT EXISTS enquiries (
                      id BIGINT AUTO_INCREMENT PRIMARY KEY,
                      name VARCHAR(80) NOT NULL, email VARCHAR(120) NOT NULL,
                      destination VARCHAR(120) NOT NULL, travel_month VARCHAR(20),
                      travellers INT NOT NULL DEFAULT 1, budget VARCHAR(60),
                      message VARCHAR(700), created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )''')
            return
        except Exception as exc:
            last = exc; time.sleep(10)
    app.logger.exception('Database schema initialization failed: %s', last)

@app.get('/')
def home():
    return send_from_directory('frontend', 'index.html')

@app.get('/health')
def health():
    try:
        with connect() as conn:
            with conn.cursor() as cur: cur.execute('SELECT 1')
        return jsonify(status='ok', application='Flying Ruby', database='connected'), 200
    except Exception as exc:
        app.logger.error('Health check database failure: %s', exc)
        return jsonify(status='degraded', application='Flying Ruby', database='unavailable'), 503

@app.post('/api/enquiries')
def create_enquiry():
    data = request.get_json(silent=True) or {}
    required = ['name', 'email', 'destination']
    if any(not str(data.get(k, '')).strip() for k in required):
        return jsonify(error='Name, email and destination are required.'), 400
    try:
        travellers = max(1, min(20, int(data.get('people') or 1)))
    except (ValueError, TypeError):
        return jsonify(error='Travellers must be a number.'), 400
    values = (str(data['name'])[:80], str(data['email'])[:120], str(data['destination'])[:120],
              str(data.get('month') or '')[:20], travellers, str(data.get('budget') or '')[:60],
              str(data.get('message') or '')[:700])
    try:
        with connect() as conn:
            with conn.cursor() as cur:
                cur.execute('''INSERT INTO enquiries
                  (name,email,destination,travel_month,travellers,budget,message)
                  VALUES (%s,%s,%s,%s,%s,%s,%s)''', values)
                enquiry_id = cur.lastrowid
        return jsonify(message='Your enquiry has been saved. Our travel desk can follow up.', enquiry_id=enquiry_id), 201
    except Exception as exc:
        app.logger.exception('Could not save enquiry: %s', exc)
        return jsonify(error='We could not save your enquiry right now. Please try again later.'), 503

if __name__ == '__main__':
    ensure_schema()
    app.run(host='0.0.0.0', port=8080)
