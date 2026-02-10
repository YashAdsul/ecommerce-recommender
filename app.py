print("🔥 Starting app.py - TEST")
from flask import Flask, render_template, request
print("✅ Flask imported!")

try:
    from recommender import RecommendationEngine
    engine = RecommendationEngine()
    print("✅ ML Model LOADED!")
except Exception as e:
    print(f"❌ ERROR: {e}")
    engine = None

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    recommendations = None
    error = None
    
    if request.method == 'POST':
        try:
            user_id = int(request.form['user_id'])
            if 1 <= user_id <= 50 and engine:
                recommendations = engine.get_recommendations(user_id)
                print(f"✅ Recommendations for user {user_id}")
            else:
                error = "User ID 1-50 required"
        except:
            error = "Invalid input"
    
    return render_template('index.html', recommendations=recommendations, error=error)

if __name__ == '__main__':
    print("🌐 LAUNCHING WEB SERVER...")
    print("📱 OPEN: http://127.0.0.1:5000")
    app.run(debug=True, port=5000)
