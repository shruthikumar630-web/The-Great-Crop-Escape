from flask import Flask, render_template, session, redirect, url_for
import os
from datetime import timedelta

# Import config
from config import config
# Import database and models
from database.models import db, User, Post, Crop, CropDatabase

def create_app(config_name=None):
    if config_name is None:
       config_name = os.environ.get('APP_ENV', 'development')
    
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # Initialize database
    db.init_app(app)
    
    # ============================================
    # REGISTER BLUEPRINTS
    # ============================================
    from routes.auth_routes import auth_bp
    from routes.crop_routes import crop_bp
    from routes.post_routes import post_bp
    from routes.api_routes import api_bp
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(crop_bp)
    app.register_blueprint(post_bp)
    app.register_blueprint(api_bp)
    
    # ============================================
    # TEMPLATE ROUTES
    # ============================================
    
    @app.route('/')
    def index():
        return render_template('index.html')
    
    @app.route('/home')
    def home():
        if 'user_id' not in session:
            return redirect(url_for('auth.login'))
        return render_template('home.html')
    
    @app.route('/dashboard')
    def dashboard():
        if 'user_id' not in session:
            return redirect(url_for('auth.login'))
        
        user = User.query.get(session['user_id'])
        crops = Crop.query.filter_by(user_id=session['user_id']).all()
        return render_template('dashboard.html', crops=crops, user=user)
    
    @app.route('/crop-variety')
    def crop_variety():
        if 'user_id' not in session:
            return redirect(url_for('auth.login'))
        
        crops = CropDatabase.query.all()
        return render_template('crop_variety.html', crops=crops)
    
    @app.route('/weather')
    def weather():
        if 'user_id' not in session:
            return redirect(url_for('auth.login'))
        return render_template('weather.html')
    
    @app.route('/market-price')
    def market_price():
        if 'user_id' not in session:
            return redirect(url_for('auth.login'))
        return render_template('market_price.html')
    
    @app.route('/chat-bot')
    def chat_bot():
        if 'user_id' not in session:
            return redirect(url_for('auth.login'))
        return render_template('chat_bot.html')
    
    @app.route('/logout')
    def logout():
        session.clear()
        return redirect(url_for('index'))
    
    # ============================================
    # CONTEXT PROCESSORS
    # ============================================
    
    @app.context_processor
    def inject_user():
        """Inject user into all templates"""
        user = None
        if 'user_id' in session:
            user = User.query.get(session['user_id'])
        return {'current_user': user}
    
    return app

# Create the application instance
app = create_app()

def init_db():
    """Fallback initialization for internal use"""
    with app.app_context():
        from database.init_db import init_database
        init_database(app, db)

if __name__ == '__main__':
    # For internal use/dev running
    app.run(debug=True, host='0.0.0.0', port=5000)
