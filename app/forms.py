from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, TextAreaField, SelectField, FileField, SubmitField, PasswordField, BooleanField
from wtforms.validators import DataRequired, Email, Length, NumberRange, Optional

class LoginForm(FlaskForm):
    username = StringField('Doctor Name', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember = BooleanField('Remember Me')
    submit = SubmitField('Login')

class SignupForm(FlaskForm):
    username = StringField('Doctor Name', validators=[DataRequired(), Length(min=2, max=150)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired()])
    submit = SubmitField('Sign Up')

class PatientForm(FlaskForm):
    name = StringField('Patient Name', validators=[DataRequired()])
    age = IntegerField('Age', validators=[DataRequired(), NumberRange(min=1, max=120)])
    gender = SelectField('Gender', choices=[('male', 'Male'), ('female', 'Female'), ('other', 'Other')], validators=[DataRequired()])
    blood_type = SelectField(
        'Blood Type',
        choices=[
            ('', 'Select blood type'),
            ('A+', 'A+'), ('A-', 'A-'),
            ('B+', 'B+'), ('B-', 'B-'),
            ('AB+', 'AB+'), ('AB-', 'AB-'),
            ('O+', 'O+'), ('O-', 'O-')
        ]
    )
    contact_number = StringField('Contact Number', validators=[Optional(), Length(max=20)])
    email = StringField('Email', validators=[Optional(), Email(), Length(max=150)])
    height = IntegerField('Height (cm)', validators=[DataRequired(), NumberRange(min=30, max=250)])
    weight = IntegerField('Weight (kg)', validators=[DataRequired(), NumberRange(min=2, max=300)])
    blood_pressure = StringField('Blood Pressure', validators=[Optional(), Length(max=20)])
    heart_rate = IntegerField('Heart Rate (bpm)', validators=[Optional(), NumberRange(min=20, max=250)])
    symptoms = TextAreaField('Symptoms (comma-separated)', validators=[DataRequired()])
    diagnosed_disease = StringField('Diagnosed Disease (Optional)', validators=[Optional(), Length(max=200)])
    medical_history = TextAreaField('Previous Medical History')
    previous_treatments = TextAreaField('Previous Treatments Taken')
    allergies = TextAreaField('Allergies')
    duration = StringField('Duration of Illness')
    report = FileField('Upload Report (PDF/Image)')
    submit = SubmitField('Analyze')