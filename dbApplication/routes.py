from flask import render_template, request
from flask_login import login_user, logout_user, login_required, current_user

from models import Person, User

def register_routes(app, db, bcrypt):

    @app.route('/', methods=['GET', 'POST'])
    def index():
        if current_user.is_authenticated:
            return str(current_user.username)
        else:
            return 'You are not logged in'
        # return str(current_user.username)
    
    @app.route('/login/<uid>', methods=['GET', 'POST'])
    def login(uid):
        user = User.query.get(uid)
        login_user(user)
        return 'Logged in successfully'
    
    @app.route('/logout/<uid>', methods=['GET', 'POST'])
    def logout(uid):
        logout_user()
        return 'Logged out successfully'


    
