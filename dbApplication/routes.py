from flask import render_template, request
from flask_login import login_user, logout_user, login_required, current_user

from models import Person, User

def register_routes(app, db, bcrypt):

    @app.route('/')
    def index():
        return render_template('index.html')
    
    @app.route('/signup', methods=['GET', 'POST'])
    def Signup():
        if request.method == 'GET':
            return render_template('signup.html')
        elif request.method == 'POST':
            pass
    
    @app.route('/login/<uid>', methods=['GET', 'POST'])
    def login(uid):
        user = User.query.get(uid)
        login_user(user)
        return 'Logged in successfully'
    
    @app.route('/logout/<uid>', methods=['GET', 'POST'])
    def logout(uid):
        logout_user()
        return 'Logged out successfully'


    
