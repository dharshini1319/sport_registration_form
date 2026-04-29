from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.debug = True

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hr.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Students(db.Model):
    reg_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=True)
    dob = db.Column(db.Date, nullable=True)
    email = db.Column(db.String(100), nullable=True)
    gender = db.Column(db.String(20), nullable=True) # Changed from Enum for simplicity and better compatibility with forms
    contact = db.Column(db.String(20), nullable=True)
    emgy_contact = db.Column(db.String(20), nullable=True)
    blood_group = db.Column(db.String(10), nullable=True)
    sport = db.Column(db.String(50), nullable=True)
    level = db.Column(db.String(20), nullable=True)
    attachment = db.Column(db.LargeBinary, nullable=True)

with app.app_context():
    db.create_all()

@app.route("/")
def index():
    students = Students.query.all()
    return render_template("index.html", client=students)

@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        name = request.form.get('name')
        dob_str = request.form.get('dob')
        email = request.form.get('email')
        gender = request.form.get('gender')
        contact = request.form.get('contact')
        emgy_contact = request.form.get('emgy_contact')
        blood_group = request.form.get('blood_group')
        sport = request.form.get('sport')
        level = request.form.get('level')
        
        # Handle Date
        dob = None
        if dob_str:
            dob = datetime.strptime(dob_str, "%Y-%m-%d").date()
        
        # Handle File Attachment
        attachment_file = request.files.get('attachment')
        attachment_data = attachment_file.read() if attachment_file else None

        new_student = Students(
            name=name,
            dob=dob,
            email=email,
            gender=gender,
            contact=contact,
            emgy_contact=emgy_contact,
            blood_group=blood_group,
            sport=sport,
            level=level,
            attachment=attachment_data
        )
        db.session.add(new_student)
        db.session.commit()
        return redirect(url_for('index'))
    
    return render_template("add.html")

@app.route('/edit/<int:reg_id>')
def edit_client(reg_id):
    student = Students.query.get_or_404(reg_id)
    return render_template('edit.html', emp=student)

@app.route('/update/<int:reg_id>', methods=['POST'])
def update_client(reg_id):
    student = Students.query.get_or_404(reg_id)

    student.name = request.form.get('name')
    dob_str = request.form.get('dob')
    if dob_str:
        student.dob = datetime.strptime(dob_str, "%Y-%m-%d").date()
    
    student.email = request.form.get('email')
    student.gender = request.form.get('gender')
    student.contact = request.form.get('contact')
    student.emgy_contact = request.form.get('emgy_contact')
    student.blood_group = request.form.get('blood_group')
    student.sport = request.form.get('sport')
    student.level = request.form.get('level')

    attachment_file = request.files.get('attachment')
    if attachment_file and attachment_file.filename != '':
        student.attachment = attachment_file.read()

    db.session.commit()
    return redirect(url_for('index'))

@app.route('/delete/<int:reg_id>')
def delete_client(reg_id):
    student = Students.query.get_or_404(reg_id)
    db.session.delete(student)
    db.session.commit()
    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(debug=True)
    

