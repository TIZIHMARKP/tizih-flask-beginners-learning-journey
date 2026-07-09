from flask import render_template, request, redirect, url_for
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
            username = request.form.get('username')
            password = request.form.get('password')

            hashed_password = bcrypt.generate_password_hash(password)

            user = User(username=username, password=hashed_password)

            db.session.add(user)
            db.session.commit()

            return redirect(url_for('index'))
    
    @app.route('/login', methods=['GET', 'POST'])
    def Signup():
        if request.method == 'GET':
            return render_template('login.html')
        elif request.method == 'POST':
            pass
    
    @app.route('/logout/<uid>', methods=['GET', 'POST'])
    def logout(uid):
        logout_user()
        return 'Logged out successfully'


    
