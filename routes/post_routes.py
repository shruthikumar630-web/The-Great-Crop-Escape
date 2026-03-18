from flask import Blueprint, request, jsonify, session
from database.models import db, Post, User
from utils.decorators import login_required

post_bp = Blueprint('posts', __name__)

# ============================================
# CREATE POST ROUTE
# ============================================

@post_bp.route('/api/create-post', methods=['POST'])
@login_required
def create_post():
    """Create a new post (adviser only)"""
    
    try:
        user = User.query.get(session['user_id'])
        
        if user.role != 'adviser':
            return jsonify({'error': 'Only advisers can create posts'}), 403
        
        data = request.get_json()
        
        # Validate required fields
        if not data.get('content'):
            return jsonify({'error': 'Content is required'}), 400
        
        # Create post
        post = Post(
            user_id=session['user_id'],
            title=data.get('title', 'Update'),
            content=data['content'],
            category=data.get('category', 'news')
        )
        
        db.session.add(post)
        db.session.commit()
        
        return jsonify({
            'message': 'Post created successfully',
            'post': post.to_dict()
        }), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# ============================================
# GET ALL POSTS ROUTE
# ============================================

@post_bp.route('/api/get-posts', methods=['GET'])
@login_required
def get_posts():
    """Get all posts"""
    
    try:
        # Get pagination parameters
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        category = request.args.get('category', None)
        
        # Build query
        query = Post.query
        
        if category:
            query = query.filter_by(category=category)
        
        # Order by created_at descending
        query = query.order_by(Post.created_at.desc())
        
        # Paginate
        posts = query.paginate(page=page, per_page=per_page)
        
        return jsonify({
            'posts': [post.to_dict() for post in posts.items],
            'total': posts.total,
            'pages': posts.pages,
            'current_page': page
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============================================
# GET SINGLE POST ROUTE
# ============================================

@post_bp.route('/api/post/<int:post_id>', methods=['GET'])
@login_required
def get_post(post_id):
    """Get single post"""
    
    try:
        post = Post.query.get(post_id)
        
        if not post:
            return jsonify({'error': 'Post not found'}), 404
        
        return jsonify(post.to_dict()), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============================================
# UPDATE POST ROUTE
# ============================================

@post_bp.route('/api/post/<int:post_id>', methods=['PUT'])
@login_required
def update_post(post_id):
    """Update post (adviser only)"""
    
    try:
        post = Post.query.get(post_id)
        
        if not post:
            return jsonify({'error': 'Post not found'}), 404
        
        if post.user_id != session['user_id']:
            return jsonify({'error': 'Unauthorized'}), 403
        
        data = request.get_json()
        
        # Update fields
        if 'title' in data:
            post.title = data['title']
        if 'content' in data:
            post.content = data['content']
        if 'category' in data:
            post.category = data['category']
        
        db.session.commit()
        
        return jsonify({
            'message': 'Post updated successfully',
            'post': post.to_dict()
        }), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# ============================================
# DELETE POST ROUTE
# ============================================

@post_bp.route('/api/post/<int:post_id>', methods=['DELETE'])
@login_required
def delete_post(post_id):
    """Delete post (adviser only)"""
    
    try:
        post = Post.query.get(post_id)
        
        if not post:
            return jsonify({'error': 'Post not found'}), 404
        
        if post.user_id != session['user_id']:
            return jsonify({'error': 'Unauthorized'}), 403
        
        db.session.delete(post)
        db.session.commit()
        
        return jsonify({'message': 'Post deleted successfully'}), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# ============================================
# GET POSTS BY ADVISER ROUTE
# ============================================

@post_bp.route('/api/adviser/<int:adviser_id>/posts', methods=['GET'])
@login_required
def get_adviser_posts(adviser_id):
    """Get all posts by a specific adviser"""
    
    try:
        adviser = User.query.get(adviser_id)
        
        if not adviser or adviser.role != 'adviser':
            return jsonify({'error': 'Adviser not found'}), 404
        
        posts = Post.query.filter_by(user_id=adviser_id).order_by(Post.created_at.desc()).all()
        
        return jsonify({
            'adviser': adviser.to_dict(),
            'posts': [post.to_dict() for post in posts]
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500