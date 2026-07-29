from flask import Flask, render_template, request, redirect, session, url_for, flash, send_file, jsonify
from models import db, Admin, Record, DuplicateLog
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, date
import csv
import io
import math

app = Flask(__name__)
app.secret_key = "codealpha_secret_2024"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()
    if not Admin.query.filter_by(username="admin").first():
        db.session.add(Admin(
            username="admin",
            password=generate_password_hash("admin123")
        ))
        db.session.commit()


def login_required(f):
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        if "admin" not in session:
            return redirect("/")
        return f(*args, **kwargs)
    return decorated


# ── AUTH ──────────────────────────────────────────────────────────────────────

@app.route("/")
def login():
    if "admin" in session:
        return redirect("/dashboard")
    return render_template("login.html")


@app.route("/login", methods=["POST"])
def do_login():
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")
    admin = Admin.query.filter_by(username=username).first()
    if admin and check_password_hash(admin.password, password):
        session["admin"] = username
        return redirect("/dashboard")
    flash("Invalid username or password.", "danger")
    return redirect("/")


@app.route("/logout")
def logout():
    session.clear()
    flash("Logged out successfully.", "success")
    return redirect("/")


# ── DASHBOARD ─────────────────────────────────────────────────────────────────

@app.route("/dashboard")
@login_required
def dashboard():
    total = Record.query.count()
    duplicates_blocked = DuplicateLog.query.count()
    today_count = Record.query.filter(
        db.func.date(Record.created_at) == date.today()
    ).count()
    recent = Record.query.order_by(Record.created_at.desc()).limit(5).all()
    recent_logs = DuplicateLog.query.order_by(DuplicateLog.attempted_at.desc()).limit(5).all()

    # Chart data: records per day (last 7 days)
    from collections import defaultdict
    from datetime import timedelta
    chart_labels = []
    chart_data = []
    for i in range(6, -1, -1):
        d = date.today() - timedelta(days=i)
        count = Record.query.filter(db.func.date(Record.created_at) == d).count()
        chart_labels.append(d.strftime("%b %d"))
        chart_data.append(count)

    return render_template("dashboard.html",
        total=total,
        duplicates_blocked=duplicates_blocked,
        today_count=today_count,
        recent=recent,
        recent_logs=recent_logs,
        chart_labels=chart_labels,
        chart_data=chart_data,
        admin=session["admin"]
    )


# ── ADD RECORD ────────────────────────────────────────────────────────────────

@app.route("/add", methods=["GET", "POST"])
@login_required
def add_record():
    if request.method == "POST":
        name  = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        phone = request.form.get("phone", "").strip()

        if not name or not email or not phone:
            flash("All fields are required.", "danger")
            return redirect("/add")

        # Check for duplicates
        dup_email = Record.query.filter_by(email=email).first()
        dup_phone = Record.query.filter_by(phone=phone).first()

        if dup_email or dup_phone:
            conflict = "Email" if dup_email else "Phone"
            if dup_email and dup_phone:
                conflict = "Email & Phone"
            db.session.add(DuplicateLog(
                attempted_name=name,
                attempted_email=email,
                attempted_phone=phone,
                conflict_field=conflict
            ))
            db.session.commit()
            flash(f"⚠️ Duplicate Detected! Conflict on: {conflict}. Record not saved.", "danger")
            return redirect("/add")

        db.session.add(Record(name=name, email=email, phone=phone))
        db.session.commit()
        flash("✅ Record added successfully!", "success")
        return redirect("/records")

    return render_template("add_record.html")


# ── RECORDS ───────────────────────────────────────────────────────────────────

@app.route("/records")
@login_required
def records():
    search = request.args.get("search", "").strip()
    page   = int(request.args.get("page", 1))
    per_page = 10

    query = Record.query
    if search:
        query = query.filter(
            Record.name.ilike(f"%{search}%") |
            Record.email.ilike(f"%{search}%") |
            Record.phone.ilike(f"%{search}%")
        )

    total = query.count()
    pages = math.ceil(total / per_page) if total else 1
    recs  = query.order_by(Record.created_at.asc()).offset((page-1)*per_page).limit(per_page).all()
    start_index = (page-1) * per_page

    return render_template("records.html",
        records=recs,
        search=search,
        page=page,
        pages=pages,
        total=total,
        start=start_index
    )


# ── EDIT ──────────────────────────────────────────────────────────────────────

@app.route("/edit/<int:id>", methods=["GET", "POST"])
@login_required
def edit(id):
    record = Record.query.get_or_404(id)
    if request.method == "POST":
        new_email = request.form.get("email", "").strip().lower()
        new_phone = request.form.get("phone", "").strip()

        # Check conflicts excluding self
        dup_email = Record.query.filter(Record.email == new_email, Record.id != id).first()
        dup_phone = Record.query.filter(Record.phone == new_phone, Record.id != id).first()

        if dup_email or dup_phone:
            conflict = "Email" if dup_email else "Phone"
            flash(f"⚠️ Conflict on {conflict}. Update rejected.", "danger")
            return redirect(f"/edit/{id}")

        record.name  = request.form.get("name", "").strip()
        record.email = new_email
        record.phone = new_phone
        db.session.commit()
        flash("✅ Record updated successfully!", "success")
        return redirect("/records")

    return render_template("edit_record.html", record=record)


# ── DELETE ────────────────────────────────────────────────────────────────────

@app.route("/delete/<int:id>")
@login_required
def delete(id):
    record = Record.query.get_or_404(id)
    db.session.delete(record)
    db.session.commit()
    flash("🗑️ Record deleted.", "info")
    return redirect("/records")


# ── DUPLICATE LOG ─────────────────────────────────────────────────────────────

@app.route("/duplicate-log")
@login_required
def duplicate_log():
    logs = DuplicateLog.query.order_by(DuplicateLog.attempted_at.desc()).all()
    return render_template("duplicate_log.html", logs=logs)


# ── EXPORT CSV ────────────────────────────────────────────────────────────────

@app.route("/export")
@login_required
def export():
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["ID", "Name", "Email", "Phone", "Created At"])
    for r in Record.query.order_by(Record.created_at.desc()).all():
        writer.writerow([r.id, r.name, r.email, r.phone, r.created_at.strftime("%Y-%m-%d %H:%M")])
    output.seek(0)
    return send_file(
        io.BytesIO(output.getvalue().encode()),
        as_attachment=True,
        download_name=f"records_{date.today()}.csv",
        mimetype="text/csv"
    )


# ── API: LIVE DUPLICATE CHECK ─────────────────────────────────────────────────

@app.route("/api/check", methods=["POST"])
@login_required
def api_check():
    data  = request.json
    email = (data.get("email") or "").strip().lower()
    phone = (data.get("phone") or "").strip()
    result = {"email": False, "phone": False}
    if email:
        result["email"] = bool(Record.query.filter_by(email=email).first())
    if phone:
        result["phone"] = bool(Record.query.filter_by(phone=phone).first())
    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)
