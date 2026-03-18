from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

# ============================================
# USER MODEL
# ============================================

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    phone = db.Column(db.String(10), nullable=False)
    role = db.Column(db.String(20), nullable=False, default='farmer')  # farmer or adviser
    location = db.Column(db.String(100), nullable=False)
    
    # Adviser specific fields
    organization = db.Column(db.String(100))
    profession = db.Column(db.String(100))
    job_title = db.Column(db.String(100))
    gov_id = db.Column(db.String(100))
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    crops = db.relationship('Crop', backref='farmer', lazy=True, cascade='all, delete-orphan')
    posts = db.relationship('Post', backref='author', lazy=True, cascade='all, delete-orphan')
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'role': self.role,
            'location': self.location,
            'created_at': self.created_at.isoformat()
        }

# ============================================
# CROP MODEL
# ============================================

class Crop(db.Model):
    __tablename__ = 'crops'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    crop_variety = db.Column(db.String(100), nullable=False)
    soil_type = db.Column(db.String(50), nullable=False)
    duration = db.Column(db.Integer, nullable=False)  # In days
    seeding_date = db.Column(db.Date, nullable=False)
    land_area = db.Column(db.Float, nullable=False)  # In hectares
    water_facility = db.Column(db.String(50), nullable=False)
    expected_yield = db.Column(db.String(50), nullable=False)
    total_cost = db.Column(db.Float, default=0)
    is_completed = db.Column(db.Boolean, default=False)
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    weekly_updates = db.relationship('WeeklyUpdate', backref='crop', lazy=True, cascade='all, delete-orphan')
    
    def to_dict(self):
        return {
            'id': self.id,
            'crop_variety': self.crop_variety,
            'soil_type': self.soil_type,
            'duration': self.duration,
            'seeding_date': self.seeding_date.isoformat(),
            'land_area': self.land_area,
            'water_facility': self.water_facility,
            'expected_yield': self.expected_yield,
            'total_cost': self.total_cost,
            'is_completed': self.is_completed
        }

# ============================================
# WEEKLY UPDATE MODEL
# ============================================

class WeeklyUpdate(db.Model):
    __tablename__ = 'weekly_updates'
    
    id = db.Column(db.Integer, primary_key=True)
    crop_id = db.Column(db.Integer, db.ForeignKey('crops.id'), nullable=False, index=True)
    week_number = db.Column(db.Integer, nullable=False)
    plant_height = db.Column(db.String(50))  # e.g., "15 cm"
    leaf_color = db.Column(db.String(50))    # e.g., "Green"
    fertilizer_cost = db.Column(db.Float, default=0)
    labor_cost = db.Column(db.Float, default=0)
    pest_cost = db.Column(db.Float, default=0)
    seed_cost = db.Column(db.Float, default=0)
    total_week_cost = db.Column(db.Float, default=0)
    notes = db.Column(db.Text)
    
    # Timestamps
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'week_number': self.week_number,
            'plant_height': self.plant_height,
            'leaf_color': self.leaf_color,
            'fertilizer_cost': self.fertilizer_cost,
            'labor_cost': self.labor_cost,
            'pest_cost': self.pest_cost,
            'seed_cost': self.seed_cost,
            'total_week_cost': self.total_week_cost,
            'notes': self.notes
        }

# ============================================
# POST MODEL
# ============================================

class Post(db.Model):
    __tablename__ = 'posts'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(50), nullable=False)  # news, advice, update
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'author': self.author.name,
            'author_id': self.user_id,
            'author_role': self.author.role,
            'title': self.title,
            'content': self.content,
            'category': self.category,
            'created_at': self.created_at.isoformat()
        }

# ============================================
# CROP DATABASE MODEL
# ============================================

class CropDatabase(db.Model):
    __tablename__ = 'crop_database'
    
    id = db.Column(db.Integer, primary_key=True)
    crop_name = db.Column(db.String(100), nullable=False, index=True)
    variety = db.Column(db.String(100), nullable=False)
    soil_type = db.Column(db.String(50), nullable=False)
    season = db.Column(db.String(50), nullable=False)  # Kharif, Rabi, Summer, Winter
    duration_days = db.Column(db.Integer, nullable=False)
    water_requirement = db.Column(db.String(50), nullable=False)  # e.g., "1200mm"
    fertilizer = db.Column(db.String(200), nullable=False)  # e.g., "NPK 120-60-60"
    pesticide = db.Column(db.String(200), nullable=False)
    avg_yield = db.Column(db.String(50), nullable=False)  # e.g., "4 ton/ha"
    temperature_range = db.Column(db.String(50), nullable=False)  # e.g., "25-30°C"
    humidity_range = db.Column(db.String(50), nullable=False)  # e.g., "70-80%"
    
    def to_dict(self):
        return {
            'id': self.id,
            'crop_name': self.crop_name,
            'variety': self.variety,
            'soil_type': self.soil_type,
            'season': self.season,
            'duration_days': self.duration_days,
            'water_requirement': self.water_requirement,
            'fertilizer': self.fertilizer,
            'pesticide': self.pesticide,
            'avg_yield': self.avg_yield,
            'temperature_range': self.temperature_range,
            'humidity_range': self.humidity_range
        }

# ============================================
# MARKET PRICE MODEL
# ============================================

class MarketPrice(db.Model):
    __tablename__ = 'market_prices'
    
    id = db.Column(db.Integer, primary_key=True)
    crop_name = db.Column(db.String(100), nullable=False, index=True)
    location = db.Column(db.String(100), nullable=False)
    price_per_kg = db.Column(db.Float, nullable=False)
    unit = db.Column(db.String(20), default='kg')
    
    # Timestamps
    date_updated = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    __table_args__ = (db.Index('idx_crop_location', 'crop_name', 'location'),)
    
    def to_dict(self):
        return {
            'id': self.id,
            'crop_name': self.crop_name,
            'location': self.location,
            'price_per_kg': self.price_per_kg,
            'unit': self.unit,
            'date_updated': self.date_updated.isoformat()
        }