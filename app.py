from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from extensions import db, login_manager
from config import Config
import os

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize extensions
    CORS(app)
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    # JWTManager(app) - Removed for SSR

    @login_manager.user_loader
    def load_user(user_id):
        from models.user import User
        return User.query.get(int(user_id))

    # Serve the landing page
    @app.route('/')
    def index():
        from flask import render_template
        from models.user import User
        from models.skill import Skill
        from models.session import Session
        
        # Fetch Top Teachers (High rating, high review count)
        top_teachers = User.query.filter(User.rating >= 4.0).order_by(User.rating.desc(), User.review_count.desc()).limit(4).all()
        
        # Prepare teacher data with one of their teaching skills
        teacher_showcase = []
        for teacher in top_teachers:
            top_skill = Skill.query.filter_by(user_id=teacher.id, skill_type='teaching').first()
            if top_skill:
                teacher_showcase.append({
                    'user': teacher,
                    'skill': top_skill
                })
        
        # Platform Stats
        stats = {
            'users': User.query.count(),
            'skills': Skill.query.filter_by(skill_type='teaching').count(),
            'sessions': Session.query.filter_by(status='completed').count() + 12 # Adding a small baseline for "active" feel
        }
        
        return render_template('index.html', teachers=teacher_showcase, stats=stats)

    with app.app_context():
        # Import and register blueprints
        from routes.auth import auth_bp
        from routes.users import users_bp
        from routes.messages import messages_bp
        from routes.sessions import sessions_bp
        from routes.notifications import notifications_bp
        from routes.admin import admin_bp

        app.register_blueprint(auth_bp, url_prefix='/auth')
        app.register_blueprint(users_bp, url_prefix='/users')
        app.register_blueprint(messages_bp, url_prefix='/messages')
        app.register_blueprint(sessions_bp, url_prefix='/sessions')
        app.register_blueprint(notifications_bp, url_prefix='/notifications')
        app.register_blueprint(admin_bp, url_prefix='/admin')

        @app.errorhandler(403)
        def forbidden_error(error):
            from flask import render_template
            return render_template('error.html', title="403 - Access Forbidden",
                                 message="You don't have permission to access this page.",
                                 icon="shield-off"), 403

        @app.errorhandler(404)
        def not_found_error(error):
            from flask import render_template
            return render_template('error.html', title="404 - Page Not Found", 
                                 message="The page you're looking for doesn't exist or has been moved.",
                                 icon="search-x"), 404

        @app.errorhandler(500)
        def internal_error(error):
            from flask import render_template
            db.session.rollback()
            return render_template('error.html', title="500 - Server Error", 
                                 message="Something went wrong on our end. We're looking into it!",
                                 icon="server-crash"), 500

        # Create database tables if they don't exist
        db.create_all()

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)
