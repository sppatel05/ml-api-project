from flask import Flask, request,jsonify
import pickle
import sqlite3

app = Flask(__name__)
def init_db():
    conn = sqlite3.connect("data.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS predictions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        age INTEGER,
        salary INTEGER,
        prediction REAL
    )
    """)
    conn.commit()
    conn.close()

init_db()
#Data retrival
@app.route('/data', methods=['GET'])
def get_data():
    conn = sqlite3.connect("data.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM predictions")
    rows = cursor.fetchall()
    conn.close()
    
    data = []
    for row in rows:
        data.append({
          "id": row[0],
          "age": row[1],
          "salary": row[2],
          "prediction": row[3]
        })
    return jsonify(data)

@app.route('/')
def home():
    return "API RUNNING"
# Load model
with open("model.pkl","rb") as f:
    model = pickle.load(f)
@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()

    age = data.get("age")
    salary = data.get("salary")

    if age is None or salary is None:
       return jsonify({"error": "Missing input"})
    if not isinstance(age,int) or not isinstance(salary,int):
       return jsonify({"error":"Invalid input type"})
    try:
       # ML prediction
       prediction = model.predict([[age, salary]])
    
       #DB Insert
       conn = sqlite3.connect("data.db")
       cursor = conn.cursor()

       cursor.execute("INSERT INTO predictions (age, salary, prediction)VALUES (?, ?, ?)",
           (age,salary, float(prediction[0])))

       conn.commit()
       conn.close()

       #RESPONSE
       return jsonify({"prediction": float(prediction[0])})

       #ERROR HANDLING
    except Exception as e:
        return jsonify({"error": str(e)})
        
#Run app
if __name__ == "__main__":
    app.run(debug=True)