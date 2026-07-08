from flask import render_template, request

from models import Person, User

def register_routes(app, db):

    @app.route('/', methods=['GET', 'POST'])
    def index():
         
        return render_template('index.html')


    
