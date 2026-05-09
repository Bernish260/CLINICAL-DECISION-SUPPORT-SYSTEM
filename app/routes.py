from flask import Blueprint, render_template, redirect, url_for, flash, request, send_file, jsonify
from flask_login import login_user, logout_user, login_required, current_user
from app import db
from app.models import User, PatientRecord
from app.forms import LoginForm, SignupForm, PatientForm
from app.ai_logic import analyze_patient_data
from werkzeug.utils import secure_filename
import os
import json
from io import BytesIO
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    return render_template('index.html')

@bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and user.check_password(form.password.data):
            login_user(user, remember=form.remember.data)
            return redirect(url_for('main.dashboard'))
        flash('Invalid username or password')
    return render_template('login.html', form=form)

@bp.route('/signup', methods=['GET', 'POST'])
def signup():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    form = SignupForm()
    if form.validate_on_submit():
        if form.password.data != form.confirm_password.data:
            flash('Passwords do not match')
            return render_template('signup.html', form=form)
        user = User.query.filter_by(username=form.username.data).first()
        if user:
            flash('Username already exists')
            return render_template('signup.html', form=form)
        user = User.query.filter_by(email=form.email.data).first()
        if user:
            flash('Email already exists')
            return render_template('signup.html', form=form)
        new_user = User(username=form.username.data, email=form.email.data)
        new_user.set_password(form.password.data)
        if form.username.data == 'admin':
            new_user.is_admin = True
        db.session.add(new_user)
        db.session.commit()
        flash('Account created successfully')
        return redirect(url_for('main.login'))
    return render_template('signup.html', form=form)

@bp.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('main.index'))

@bp.route('/dashboard', methods=['GET', 'POST'])
@login_required
def dashboard():
    form = PatientForm()
    if form.validate_on_submit():
        # Handle file upload
        report_path = None
        if form.report.data:
            filename = secure_filename(form.report.data.filename)
            filepath = os.path.join(bp.root_path, 'static', 'uploads', filename)
            form.report.data.save(filepath)
            report_path = filename

        # Create patient record
        record = PatientRecord(
            user_id=current_user.id,
            name=form.name.data,
            age=form.age.data,
            gender=form.gender.data,
            blood_type=form.blood_type.data or None,
            contact_number=form.contact_number.data or None,
            email=form.email.data or None,
            height=form.height.data,
            weight=form.weight.data,
            blood_pressure=form.blood_pressure.data or None,
            heart_rate=form.heart_rate.data,
            symptoms=form.symptoms.data,
            diagnosed_disease=form.diagnosed_disease.data,
            medical_history=form.medical_history.data,
            previous_treatments=form.previous_treatments.data,
            allergies=form.allergies.data,
            duration=form.duration.data,
            report_path=report_path
        )
        db.session.add(record)
        db.session.commit()

        # Analyze data
        data = {
            'age': form.age.data,
            'height': form.height.data,
            'weight': form.weight.data,
            'blood_pressure': form.blood_pressure.data or '',
            'heart_rate': form.heart_rate.data,
            'symptoms': form.symptoms.data,
            'diagnosed_disease': form.diagnosed_disease.data,
            'medical_history': form.medical_history.data or '',
            'previous_treatments': form.previous_treatments.data or '',
            'allergies': form.allergies.data or '',
            'duration': form.duration.data or ''
        }
        analysis = analyze_patient_data(data)
        record.analysis_result = json.dumps(analysis)
        db.session.commit()

        return render_template('result.html', analysis=analysis, record=record)
    return render_template('dashboard.html', form=form)

@bp.route('/patient/<int:patient_id>')
@login_required
def patient_details(patient_id):
    """Display patient details"""
    patient = PatientRecord.query.get_or_404(patient_id)
    if patient.user_id != current_user.id and not current_user.is_admin:
        flash('Access denied')
        return redirect(url_for('main.dashboard'))
    return render_template('patient_details.html', patient=patient)


@bp.route('/patient/<int:patient_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_patient(patient_id):
    patient = PatientRecord.query.get_or_404(patient_id)
    if patient.user_id != current_user.id and not current_user.is_admin:
        flash('Access denied')
        return redirect(url_for('main.dashboard'))

    form = PatientForm(obj=patient)
    if form.validate_on_submit():
        if form.report.data:
            filename = secure_filename(form.report.data.filename)
            filepath = os.path.join(bp.root_path, 'static', 'uploads', filename)
            form.report.data.save(filepath)
            patient.report_path = filename

        patient.name = form.name.data
        patient.age = form.age.data
        patient.gender = form.gender.data
        patient.blood_type = form.blood_type.data or None
        patient.contact_number = form.contact_number.data or None
        patient.email = form.email.data or None
        patient.height = form.height.data
        patient.weight = form.weight.data
        patient.blood_pressure = form.blood_pressure.data or None
        patient.heart_rate = form.heart_rate.data
        patient.symptoms = form.symptoms.data
        patient.diagnosed_disease = form.diagnosed_disease.data
        patient.medical_history = form.medical_history.data
        patient.previous_treatments = form.previous_treatments.data
        patient.allergies = form.allergies.data
        patient.duration = form.duration.data

        data = {
            'age': form.age.data,
            'height': form.height.data,
            'weight': form.weight.data,
            'blood_pressure': form.blood_pressure.data or '',
            'heart_rate': form.heart_rate.data,
            'symptoms': form.symptoms.data,
            'diagnosed_disease': form.diagnosed_disease.data,
            'medical_history': form.medical_history.data or '',
            'previous_treatments': form.previous_treatments.data or '',
            'allergies': form.allergies.data or '',
            'duration': form.duration.data or ''
        }
        analysis = analyze_patient_data(data)
        patient.analysis_result = json.dumps(analysis)

        db.session.commit()
        flash('Patient record updated successfully')
        return redirect(url_for('main.patient_details', patient_id=patient.id))

    return render_template('edit_patient.html', form=form, patient=patient)

@bp.route('/admin')
@login_required
def admin():
    if not current_user.is_admin:
        flash('Access denied')
        return redirect(url_for('main.dashboard'))
    records = PatientRecord.query.all()
    return render_template('admin.html', records=records)

@bp.route('/download/<int:record_id>')
@login_required
def download_report(record_id):
    record = PatientRecord.query.get_or_404(record_id)
    if record.user_id != current_user.id and not current_user.is_admin:
        flash('Access denied')
        return redirect(url_for('main.dashboard'))

    # Generate PDF
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter)
    styles = getSampleStyleSheet()
    story = []

    story.append(Paragraph(f"Patient Analysis Report for {record.name}", styles['Title']))
    story.append(Spacer(1, 12))

    story.append(Paragraph(f"Age: {record.age} years", styles['Normal']))
    story.append(Paragraph(f"Gender: {record.gender.capitalize()}", styles['Normal']))
    if record.blood_type:
        story.append(Paragraph(f"Blood Type: {record.blood_type}", styles['Normal']))
    if record.contact_number:
        story.append(Paragraph(f"Contact Number: {record.contact_number}", styles['Normal']))
    if record.email:
        story.append(Paragraph(f"Email: {record.email}", styles['Normal']))
    story.append(Paragraph(f"Height: {record.height} cm", styles['Normal']))
    story.append(Paragraph(f"Weight: {record.weight} kg", styles['Normal']))
    if record.blood_pressure:
        story.append(Paragraph(f"Blood Pressure: {record.blood_pressure}", styles['Normal']))
    if record.heart_rate:
        story.append(Paragraph(f"Heart Rate: {record.heart_rate} bpm", styles['Normal']))
    story.append(Spacer(1, 12))

    analysis = json.loads(record.analysis_result)

    story.append(Paragraph(f"Disease Explanation: {analysis['explanation']}", styles['Normal']))
    story.append(Spacer(1, 12))

    story.append(Paragraph("Treatment Options:", styles['Heading2']))
    for opt in analysis['treatment_options']:
        story.append(Paragraph(f"- {opt['name']}: {opt['description']} (Recovery: {opt['recovery_time']})", styles['Normal']))
    story.append(Spacer(1, 12))

    story.append(Paragraph(f"Recommended Treatment: {analysis['best_treatment']['name']}", styles['Heading2']))
    story.append(Paragraph(f"Justification: {analysis['justification']}", styles['Normal']))
    story.append(Paragraph(f"Risks: {analysis['risks_impacts']}", styles['Normal']))
    story.append(Paragraph(f"Precautions: {analysis['precautions']}", styles['Normal']))

    doc.build(story)
    buffer.seek(0)

    return send_file(buffer, as_attachment=True, download_name=f'report_{record.id}.pdf', mimetype='application/pdf')

@bp.route('/chat', methods=['POST'])
@login_required
def chat():
    message = request.json.get('message', '').lower()
    responses = {
        'hello': 'Hello! How can I help you with your health analysis?',
        'help': 'I can guide you on using the system. Ask about symptoms, treatments, or general health tips.',
        'symptoms': 'Please describe your symptoms in detail when filling the form.',
        'treatment': 'The AI will suggest treatments based on your data.',
        'default': 'I\'m here to assist. Please ask a specific question.'
    }
    response = responses.get(message, responses['default'])
    return jsonify({'response': response})