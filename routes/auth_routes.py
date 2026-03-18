from flask import Blueprint, render_template, request, jsonify, session, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash
from database.models import db, User
from utils.validators import validate_email, validate_phone, validate_password

auth_bp = Blueprint('auth', __name__)

# ============================================
# REGISTRATION ROUTE
# ============================================

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """Handle user registration"""
    
    if request.method == 'POST':
        try:
            data = request.get_json()
            
            # Validate required fields
            if not all(key in data for key in ['name', 'email', 'password', 'phone', 'role', 'location']):
                return jsonify({'error': 'Missing required fields'}), 400
            
            # Validate email
            if not validate_email(data['email']):
                return jsonify({'error': 'Invalid email format'}), 400
            
            # Check if email already exists
            if User.query.filter_by(email=data['email']).first():
                return jsonify({'error': 'Email already registered'}), 400
            
            # Validate phone
            if not validate_phone(data['phone']):
                return jsonify({'error': 'Invalid phone number (must be 10 digits)'}), 400
            
            # Validate password
            if not validate_password(data['password']):
                return jsonify({'error': 'Password must be at least 8 characters with uppercase, lowercase, and numbers'}), 400
            
            # Create new user
            user = User(
                name=data['name'],
                email=data['email'],
                phone=data['phone'],
                role=data.get('role', 'farmer'),
                location=data['location'],
                organization=data.get('organization'),
                profession=data.get('profession'),
                job_title=data.get('job_title'),
                gov_id=data.get('gov_id')
            )
            
            # Set password
            user.set_password(data['password'])
            
            # Save to database
            db.session.add(user)
            db.session.commit()
            
            return jsonify({'message': 'Account created successfully'}), 201
        
        except Exception as e:
            db.session.rollback()
            return jsonify({'error': str(e)}), 500
    
    return render_template('register.html')

# ============================================
# LOGIN ROUTE
# ============================================

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """Handle user login"""
    
    if request.method == 'POST':
        try:
            data = request.get_json()
            
            # Validate input
            if not data.get('email') or not data.get('password'):
                return jsonify({'error': 'Email and password required'}), 400
            
            # Find user
            user = User.query.filter_by(email=data['email']).first()
            
            if not user or not user.check_password(data['password']):
                return jsonify({'error': 'Invalid email or password'}), 401
            
            # Create session
            session['user_id'] = user.id
            session['user_name'] = user.name
            session['user_role'] = user.role
            session['user_location'] = user.location
            session.permanent = True
            
            return jsonify({
                'message': 'Login successful',
                'user': user.to_dict()
            }), 200
        
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    return render_template('login.html')

# ============================================
# LOGOUT ROUTE
# ============================================

@auth_bp.route('/logout')
def logout():
    """Handle user logout"""
    
    session.clear()
    return redirect(url_for('index'))

# ============================================
# GET CURRENT USER ROUTE
# ============================================

@auth_bp.route('/api/current-user', methods=['GET'])
def get_current_user():
    """Get current logged-in user info"""
    
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    user = User.query.get(session['user_id'])
    if not user:
        session.clear()
        return jsonify({'error': 'User not found'}), 404
    
    return jsonify(user.to_dict()), 200

# ============================================
# UPDATE PROFILE ROUTE
# ============================================

@auth_bp.route('/api/update-profile', methods=['POST'])
def update_profile():
    """Update user profile"""
    
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    try:
        data = request.get_json()
        user = User.query.get(session['user_id'])
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        # Update allowed fields
        if 'name' in data:
            user.name = data['name']
        if 'phone' in data:
            if not validate_phone(data['phone']):
                return jsonify({'error': 'Invalid phone number'}), 400
            user.phone = data['phone']
        if 'location' in data:
            user.location = data['location']
        
        db.session.commit()
        
        # Update session
        session['user_name'] = user.name
        session['user_location'] = user.location
        
        return jsonify({'message': 'Profile updated successfully'}), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# ============================================
# CHANGE PASSWORD ROUTE
# ============================================

@auth_bp.route('/api/change-password', methods=['POST'])
def change_password():
    """Change user password"""
    
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    try:
        data = request.get_json()
        user = User.query.get(session['user_id'])
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        # Verify old password
        if not user.check_password(data.get('old_password')):
            return jsonify({'error': 'Incorrect old password'}), 401
        
        # Validate new password
        if not validate_password(data.get('new_password')):
            return jsonify({'error': 'Password must be at least 8 characters with uppercase, lowercase, and numbers'}), 400
        
        # Check passwords match
        if data.get('new_password') != data.get('confirm_password'):
            return jsonify({'error': 'New passwords do not match'}), 400
        
        # Update password
        user.set_password(data['new_password'])
        db.session.commit()
        
        return jsonify({'message': 'Password changed successfully'}), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500