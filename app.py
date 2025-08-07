from flask import Flask, render_template, request, redirect, url_for, session
from flask_cors import CORS
import openai
import os

app = Flask(__name__)
app.secret_key = 'your_secret_key'
CORS(app)

openai.api_key = os.getenv("OPENAI_API_KEY")

# بيانات مستخدمين تجريبية (للتجربة فقط، بدون قاعدة بيانات)
users = {"test@example.com": "password123"}

@app.route('/', methods=['GET'])
def home():
    if 'user' in session:
        return render_template('index.html', user=session['user'])
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        if users.get(email) == password:
            session['user'] = email
            return redirect(url_for('home'))
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        users[email] = password
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

@app.route('/analyze', methods=['POST'])
def analyze():
    query = request.form['query']
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": query}]
    )
    analysis = response['choices'][0]['message']['content']
    return {'analysis': analysis}

if __name__ == '__main__':
    app.run(debug=True)