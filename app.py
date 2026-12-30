from flask import Flask, render_template

app = Flask(__name__, template_folder='sites')

# 1. Halaman UTAMA
@app.route('/index.html')
@app.route('/')
def home():
    return render_template('index.html')

# 2. Halaman EDUKASI
@app.route('/edukasi.html')
def edukasi():
    return render_template('edukasi.html')

# 3. Halaman BANTUAN
@app.route('/bantuan.html')
def bantuan():
    return render_template('bantuan.html')

# 4. Halaman TOOLS
@app.route('/tools.html')
def tools():
    return render_template('tools.html')

# 5. Halaman DIREKTORI
@app.route('/connect.html')
def connect():
    return render_template('connect.html')

if __name__ == '__main__':
    app.run(debug=True)