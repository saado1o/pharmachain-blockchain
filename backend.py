from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

app = Flask(__name__)
app.secret_key = "supersecretkey"

batches = {}
ownership_history = []

users = {
    "manufacturer1": {"password": generate_password_hash("mfgpass"), "role": "manufacturer"},
    "distributor1": {"password": generate_password_hash("distpass"), "role": "distributor"},
    "regulator1": {"password": generate_password_hash("regpass"), "role": "regulator"},
    "consumer1": {"password": generate_password_hash("conspass"), "role": "consumer"},
}

def login_required(f):
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "user" not in session:
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated_function

def role_required(role):
    def decorator(f):
        from functools import wraps
        @wraps(f)
        def wrapper(*args, **kwargs):
            if session.get("role") != role:
                return "Forbidden", 403
            return f(*args, **kwargs)
        return wrapper
    return decorator

@app.route('/', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = users.get(username)
        if user and check_password_hash(user['password'], password):
            session['user'] = username
            session['role'] = user['role']
            return redirect(url_for(user['role'] + "_dashboard"))
        else:
            error = "Invalid username or password"
    return render_template('login.html', error=error)

@app.route('/logout')
@login_required
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route('/manufacturer')
@login_required
@role_required('manufacturer')
def manufacturer_dashboard():
    return render_template('manufacturer_dashboard.html')

@app.route('/distributor')
@login_required
@role_required('distributor')
def distributor_dashboard():
    return render_template('distributor_dashboard.html')

@app.route('/regulator')
@login_required
@role_required('regulator')
def regulator_dashboard():
    return render_template('regulator_dashboard.html', batches=batches)

@app.route('/consumer')
@login_required
@role_required('consumer')
def consumer_dashboard():
    return render_template('consumer_dashboard.html')

@app.route('/api/register', methods=['POST'])
@login_required
@role_required('manufacturer')
def api_register():
    data = request.json
    batch_no = data.get('batchNo')
    product_name = data.get('productName')
    expiry_date_str = data.get('expiryDate')
    if not (batch_no and product_name and expiry_date_str):
        return jsonify({"error": "Missing fields"}), 400
    if batch_no in batches:
        return jsonify({"error": "Batch already exists"}), 400
    try:
        expiry_date = datetime.strptime(expiry_date_str, "%Y-%m-%d").date()
    except Exception:
        return jsonify({"error": "Invalid expiry date format"}), 400
    batches[batch_no] = {
        "productName": product_name,
        "expiryDate": expiry_date,
        "owner": "manufacturer",
        "recalled": False,
    }
    return jsonify({"message": f"Batch {batch_no} registered successfully"}), 200

@app.route('/api/transfer', methods=['POST'])
@login_required
@role_required('distributor')
def api_transfer():
    data = request.json
    batch_no = data.get('batchNo')
    new_owner = data.get('newOwner')
    if batch_no not in batches:
        return jsonify({"error": "Batch not found"}), 404
    batches[batch_no]["owner"] = new_owner
    ownership_history.append({"batchNo": batch_no, "newOwner": new_owner, "timestamp": datetime.now().isoformat()})
    return jsonify({"message": f"Ownership of {batch_no} transferred to {new_owner}."})

@app.route('/api/recall', methods=['POST'])
@login_required
@role_required('regulator')
def api_recall():
    data = request.json
    batch_no = data.get('batchNo')
    if batch_no not in batches:
        return jsonify({"error": "Batch not found"}), 404
    batches[batch_no]["recalled"] = True
    return jsonify({"message": f"Batch {batch_no} has been recalled."})

@app.route('/api/verify/<batch_no>', methods=['GET'])
@login_required
@role_required('consumer')
def api_verify(batch_no):
    batch = batches.get(batch_no)
    if not batch:
        return jsonify({"status": "Fake"})
    today = datetime.today().date()
    if batch["recalled"]:
        return jsonify({"status": "Recalled"})
    if batch["expiryDate"] < today:
        return jsonify({"status": "Expired"})
    return jsonify({
        "status": "Authentic",
        "productName": batch["productName"],
        "expiryDate": batch["expiryDate"].isoformat(),
        "owner": batch["owner"]
    })

@app.route("/api/get_all_batches", methods=["GET"])
@login_required
@role_required("regulator")
def api_get_batches():
    safe_batches = {k: {**v, "expiryDate": v["expiryDate"].isoformat()} for k, v in batches.items()}
    return jsonify(safe_batches)

if __name__ == '__main__':
    app.run(debug=True)
