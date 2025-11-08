# C:\Users\salem\Downloads\Telegram Desktop\Main_CCMS\Main_CCMS\app\forms.py

from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, BooleanField, TextAreaField, SelectField
from wtforms.validators import DataRequired, Email, EqualTo, Length, ValidationError
import re # <--- ADD THIS IMPORT! (Or uncomment if it was there)

# Optional: Uncomment this if you add custom validation to check for existing users
from app.models import User # <--- UNCOMMENT THIS LINE!

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember = BooleanField('Remember Me')
    submit = SubmitField('Login')

class RegistrationForm(FlaskForm):
    name = StringField('Full Name', validators=[DataRequired('Full name is required.'), Length(min=2, max=100, message='Name must be between 2 and 100 characters.')])

    email = StringField('Email', validators=[DataRequired('Email address is required.'), Email('Please enter a valid email address.')])

    password = PasswordField('Password', validators=[
        DataRequired('Password is required.'),
        Length(min=8, message='Password must be at least 8 characters long.') # Changed min length to 8 to match your hint
    ])
    confirm_password = PasswordField('Confirm Password',
                                     validators=[DataRequired('Please confirm your password.'), EqualTo('password', message='Passwords must match.')])

    submit = SubmitField('Register')

    # --- START OF REQUIRED CUSTOM VALIDATORS ---

    # Custom validation for unique email
    def validate_email(self, field): # <--- UNCOMMENT THIS ENTIRE METHOD
        # This checks if the email already exists in the database
        # You MUST ensure your 'User' model (from app.models) is imported correctly
        user = User.query.filter_by(email=field.data).first()
        if user:
            raise ValidationError('That email is already registered. Please choose a different one or log in.')

    # Custom validation for password complexity (uppercase, number, symbol)
    def validate_password(self, field): # <--- ADD THIS ENTIRE METHOD
        password = field.data
        if not re.search(r'[A-Z]', password):
            raise ValidationError('Password must contain at least one uppercase letter.')
        if not re.search(r'[a-z]', password): # Added lowercase check to align with your JS and common practice
            raise ValidationError('Password must contain at least one lowercase letter.')
        if not re.search(r'[0-9]', password):
            raise ValidationError('Password must contain at least one number.')
        # This regex covers many common symbols. Adjust if you have specific allowed symbols.
        if not re.search(r'[!@#$%^&*()_+\-=\[\]{};\':"\\|,.<>\/?`~]', password):
            raise ValidationError('Password must contain at least one special character (e.g., !@#$%^&*...).')

    # --- END OF REQUIRED CUSTOM VALIDATORS ---


class ComplaintForm(FlaskForm):
    # Example fields for a complaint form
    subject = StringField('Subject', validators=[DataRequired(), Length(min=5, max=150)])

    description = TextAreaField('Description', validators=[DataRequired(), Length(min=20)])

    # Example categories. Adjust these choices based on your actual system's categories.
    category = SelectField('Category', choices=[
        ('general', 'General Inquiry'),
        ('technical', 'Technical Issue'),
        ('billing', 'Billing Issue'),
        ('feedback', 'Feedback')
    ], validators=[DataRequired()])

    submit = SubmitField('Submit Complaint')