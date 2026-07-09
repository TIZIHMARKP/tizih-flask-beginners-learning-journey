from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()



def create_app():
    app = Flask(__name__, template_folder='templates')
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///./blueprints.db'

    db.init_app(app)

    # Importing and registering all blueprints
    # from blueprintApp.blueprints.todos.routes import todos
    # from blueprintApp.blueprints.people.routes import people
    # from blueprintApp.blueprints.core.routes import core
    from todos.routes import todos
    from people.routes import people
    from core.routes import core



    app.register_blueprint(core, url_prefix='/')
    app.register_blueprint(todos, url_prefix='/todos')
    app.register_blueprint(people, url_prefix='/people')


    migrate = Migrate(app, db)

    return app

