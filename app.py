from flask import Flask, render_template_string, request, redirect, url_for

app = Flask(__name__)

# ===================== HTML BASE TEMPLATE =====================
BASE = """
<!DOCTYPE html>
<html>
<head>
    <title>ALHIDIYA COMMUNICATION</title>
    <style>
        body{margin:0;font-family:Arial;background:#0f2027;color:white}
        header{background:#000;padding:15px;text-align:center}
        nav a{color:#00ffcc;margin:10px;text-decoration:none;font-weight:bold}
        .container{padding:30px}
        table{width:100%;border-collapse:collapse}
        table,th,td{border:1px solid #00ffcc}
        th,td{padding:10px;text-align:center}
        input,button{padding:8px;width:100%;margin:5px 0}
        button{background:#00ffcc;border:none;font-weight:bold}
    </style>
</head>
<body>
<header>
<h1>ALHIDIYA COMMUNICATION</h1>
<nav>
<a href='/'>Home</a>
<a href='/employees'>Employees</a>
<a href='/salary'>Salary</a>
<a href='/products'>Products</a>
<a href='/stock'>Stock</a>
</nav>
</header>
<div class='container'>
{{content}}
</div>
</body>
</html>
"""

employees = []
products = []

@app.route('/')
def home():
    content = "<h2>Welcome to ALHIDIYA COMMUNICATION</h2><p>Mini Mobile Manufacturing Management System</p>"
    return render_template_string(BASE, content=content)

# ================= EMPLOYEE =================
@app.route('/employees', methods=['GET','POST'])
def employee():
    if request.method == 'POST':
        employees.append(request.form)
    rows = ''.join([f"<tr><td>{e['name']}</td><td>{e['role']}</td></tr>" for e in employees])
    content = f"""
    <h2>Add Employee</h2>
    <form method='post'>
    <input name='name' placeholder='Employee Name'>
    <input name='role' placeholder='Role'>
    <button>Add</button>
    </form>
    <table><tr><th>Name</th><th>Role</th></tr>{rows}</table>
    """
    return render_template_string(BASE, content=content)

# ================= SALARY =================
@app.route('/salary', methods=['GET','POST'])
def salary():
    result = ''
    if request.method == 'POST':
        total = int(request.form['basic']) + int(request.form['hra']) - int(request.form['tax'])
        result = f"<h3>Net Salary: ₹ {total}</h3>"
    content = f"""
    <h2>Salary Calculator</h2>
    <form method='post'>
    <input name='basic' placeholder='Basic Salary'>
    <input name='hra' placeholder='HRA'>
    <input name='tax' placeholder='Tax'>
    <button>Calculate</button>
    </form>{result}
    """
    return render_template_string(BASE, content=content)

# ================= PRODUCTS =================
@app.route('/products', methods=['GET','POST'])
def products_page():
    if request.method == 'POST':
        products.append(request.form)
    rows = ''.join([f"<tr><td>{p['model']}</td><td>{p['price']}</td></tr>" for p in products])
    content = f"""
    <h2>Add Mobile Product</h2>
    <form method='post'>
    <input name='model' placeholder='Model Name'>
    <input name='price' placeholder='Price'>
    <button>Add</button>
    </form>
    <table><tr><th>Model</th><th>Price</th></tr>{rows}</table>
    """
    return render_template_string(BASE, content=content)

# ================= STOCK =================
@app.route('/stock')
def stock():
    content = "<h2>Stock Management</h2><p>Current Products in Stock: " + str(len(products)) + "</p>"
    return render_template_string(BASE, content=content)

if __name__ == '__main__':
    app.run(debug=True)
