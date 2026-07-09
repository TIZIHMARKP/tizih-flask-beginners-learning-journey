from flask import render_template, Blueprint

from blueprintApp.app import db
# from blueprintApp.blueprints.todos.models import Todo

core = Blueprint('core', __name__, template_folder='templates')


@core.route('/')
def index():

    return render_template('core/index.html')




