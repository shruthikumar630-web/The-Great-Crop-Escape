from flask import Blueprint, request, jsonify, session
from database.models import db, CropDatabase, MarketPrice, Crop, User
from utils.decorators import login_required

api_bp = Blueprint('api', __name__)

# ============================================
# CROP DATA ROUTE
# ============================================

@api_bp.route('/api/crop-data', methods=['GET'])
@login_required
def get_crop_data():
    """Get crop database filtered by soil type and season"""
    
    try:
        soil_type = request.args.get('soil_type', '').strip()
        season = request.args.get('season', '').strip()
        crop_name = request.args.get('crop_name', '').strip()
        
        query = CropDatabase.query
        
        if soil_type and soil_type != 'All':
            query = query.filter(CropDatabase.soil_type.ilike(f'%{soil_type}%'))
        
        if season:
            query = query.filter(CropDatabase.season.ilike(f'%{season}%'))
        
        if crop_name:
            query = query.filter(CropDatabase.crop_name.ilike(f'%{crop_name}%'))
        
        crops = query.all()
        
        return jsonify({
            'crops': [crop.to_dict() for crop in crops]
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============================================
# MARKET PRICES ROUTE
# ============================================

@api_bp.route('/api/market-prices', methods=['GET'])
@login_required
def get_market_prices():
    """Get market prices filtered by location and crop"""
    
    try:
        location = request.args.get('location', '').strip()
        crop_name = request.args.get('crop_name', '').strip()
        
        query = MarketPrice.query
        
        if location:
            query = query.filter(MarketPrice.location.ilike(f'%{location}%'))
        
        if crop_name:
            query = query.filter(MarketPrice.crop_name.ilike(f'%{crop_name}%'))
        
        prices = query.all()
        
        if not prices:
            return jsonify({
                'prices': [],
                'message': 'No prices found for the given filters'
            }), 200
        
        return jsonify({
            'prices': [price.to_dict() for price in prices]
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============================================
# CHAT ROUTE
# ============================================

@api_bp.route('/api/chat', methods=['POST'])
@login_required
def chat():
    """AI chat endpoint"""
    
    try:
        data = request.get_json()
        message = data.get('message', '').lower()
        
        # Simple AI responses based on keywords
        responses = {
            'paddy': 'Paddy (Rice) requires Clay or Loamy soil, 120 days duration, 1200mm water. Best season: Kharif. Use NPK 120-60-60 fertilizer.',
            'rice': 'Rice grows well in flooded conditions. Recommended soil: Clay. Duration: 120 days. Water needed: 1200mm.',
            'maize': 'Maize grows in Loamy soil, 90-120 days. Water requirement: 500-600mm. Fertilizer: NPK 120-60-40.',
            'groundnut': 'Groundnut needs Sandy or Red soil, 120-150 days, 300-400mm water. Suitable for summer. Use DAP 40kg/ha.',
            'sugarcane': 'Sugarcane is a long-duration crop (365 days) best grown in Black Soil. Water: 1500mm. Fertilizer: NPK 100-80-80.',
            'market': 'Use the Market Price section to check current prices for your crops by entering your location.',
            'weather': 'Check the Weather page for real-time data and crop recommendations based on your location.',
            'cost': 'Track your crop costs in the Dashboard weekly updates section.',
            'fertilizer': 'Fertilizer depends on soil type and crop. Check crop variety for recommendations.',
            'pest': 'Common pests can be controlled with recommended pesticides. Check crop variety section for details.',
            'irrigation': 'Irrigation needs vary by crop. Use drip irrigation for water efficiency.',
            'seed': 'Seed requirement depends on crop variety and land area. Typically 20kg per hectare for most crops.',
            'soil': 'Soil type is crucial. Clay, Loamy, Sandy, Black, and Red soils suit different crops.',
            'season': 'Growing season affects crop selection. Kharif (June-Oct), Rabi (Oct-Mar), Summer (Mar-Jun).',
            'tomato': 'Tomato requires Loamy soil, 90 days, 400-500mm water. Best in winter. Fertilizer: NPK 60-60-60.',
            'cotton': 'Cotton needs Black Soil, 210 days, 600-700mm water. Kharif crop. Fertilizer: NPK 80-40-40.'
        }
        
        # Find matching response
        reply = "I'm an Agricultural AI Assistant. I can help with crop information, market prices, weather data, and cost tracking. Ask me about specific crops like paddy, maize, groundnut, or features of this website!"
        
        for keyword, response in responses.items():
            if keyword in message:
                reply = response
                break
        
        return jsonify({'response': reply}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============================================
# STATISTICS ROUTE
# ============================================

@api_bp.route('/api/statistics', methods=['GET'])
@login_required
def get_statistics():
    """Get user statistics"""
    
    try:
        from database.models import Crop, User
        
        user_id = session['user_id']
        user = User.query.get(user_id)
        
        # Get statistics
        total_crops = Crop.query.filter_by(user_id=user_id).count()
        total_cost = sum(crop.total_cost for crop in Crop.query.filter_by(user_id=user_id).all())
        total_land_area = sum(crop.land_area for crop in Crop.query.filter_by(user_id=user_id).all())
        
        return jsonify({
            'user': user.to_dict(),
            'statistics': {
                'total_crops': total_crops,
                'total_cost': total_cost,
                'total_land_area': total_land_area,
                'avg_cost_per_hectare': total_cost / total_land_area if total_land_area > 0 else 0
            }
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============================================
# SEARCH CROPS ROUTE
# ============================================

@api_bp.route('/api/search-crops', methods=['GET'])
@login_required
def search_crops():
    """Search crops in database"""
    
    try:
        query_text = request.args.get('q', '').strip()
        
        if not query_text:
            return jsonify({'crops': []}), 200
        
        crops = CropDatabase.query.filter(
            (CropDatabase.crop_name.ilike(f'%{query_text}%')) |
            (CropDatabase.variety.ilike(f'%{query_text}%'))
        ).limit(10).all()
        
        return jsonify({
            'crops': [crop.to_dict() for crop in crops]
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500