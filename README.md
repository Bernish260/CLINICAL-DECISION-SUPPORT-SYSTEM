# AI-Based Patient Disease Analysis and Treatment Recommendation System

A comprehensive web application for healthcare professionals and patients to analyze medical data and receive AI-powered treatment recommendations.

## Features

- **Patient Data Input**: Comprehensive form for patient information, symptoms, medical history, and file uploads
- **AI Analysis Engine**: Intelligent analysis considering age, symptoms, history, allergies, and severity
- **Treatment Recommendations**: Multiple treatment options with justifications and recovery timelines
- **User Authentication**: Secure login/signup system
- **Admin Dashboard**: View all patient records and manage data
- **PDF Reports**: Download detailed analysis reports
- **Interactive Charts**: Recovery timeline visualization
- **Chatbot Assistant**: AI-powered guidance for users
- **Responsive Design**: Works on desktop and mobile devices

## Technology Stack

- **Backend**: Python Flask
- **Database**: SQLite with SQLAlchemy
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Authentication**: Flask-Login
- **Forms**: Flask-WTF
- **PDF Generation**: ReportLab
- **Charts**: Chart.js

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd healthcare-ai-system
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:
   ```bash
   python run.py
   ```

5. Open your browser and navigate to `http://localhost:5000`

## Usage

1. **Sign Up**: Create a new account or login if you already have one
2. **Dashboard**: Fill out the patient data form with detailed information
3. **Analysis**: Submit the form to receive AI-powered analysis and recommendations
4. **Results**: View treatment options, recovery timelines, and download PDF reports
5. **Admin Access**: Admin users can view all patient records in the admin dashboard

## Project Structure

```
healthcare-ai-system/
├── app/
│   ├── __init__.py          # Flask app initialization
│   ├── models.py            # Database models
│   ├── routes.py            # Flask routes and logic
│   ├── forms.py             # WTForms definitions
│   ├── ai_logic.py          # Mock AI analysis logic
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css    # Custom styles
│   │   ├── js/
│   │   │   └── script.js    # Client-side JavaScript
│   │   └── uploads/         # Uploaded files
│   └── templates/           # Jinja2 templates
│       ├── base.html
│       ├── index.html
│       ├── login.html
│       ├── signup.html
│       ├── dashboard.html
│       ├── result.html
│       └── admin.html
├── config.py                # Configuration settings
├── run.py                   # Application entry point
├── requirements.txt         # Python dependencies
└── README.md
```

## Database Schema

### User Table
- id: Primary key
- username: Unique username
- email: Unique email address
- password_hash: Hashed password
- is_admin: Admin flag
- created_at: Timestamp

### PatientRecord Table
- id: Primary key
- user_id: Foreign key to User
- name: Patient name
- age: Patient age
- gender: Patient gender
- symptoms: Comma-separated symptoms
- diagnosed_disease: Diagnosed condition
- medical_history: Previous medical history
- previous_treatments: Past treatments
- allergies: Known allergies
- duration: Illness duration
- report_path: Path to uploaded report
- analysis_result: JSON string of analysis
- created_at: Timestamp

## AI Logic

The system uses rule-based logic to analyze patient data and recommend treatments. It considers:

- Patient age (elderly patients get gentler treatments)
- Medical history and previous treatments
- Allergies (avoids treatments with allergy risks)
- Disease severity and duration
- Symptom patterns

## Security Features

- Password hashing with Werkzeug
- CSRF protection with Flask-WTF
- File upload restrictions (type and size)
- User authentication required for sensitive operations
- Admin-only access to patient records

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is for educational purposes only. Not intended for real medical use.

## Disclaimer

This is a simulation system for academic purposes. The AI analysis and treatment recommendations are not based on real medical knowledge and should not be used for actual healthcare decisions.