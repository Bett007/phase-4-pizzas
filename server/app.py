#!/usr/bin/env python3

from models import db, Restaurant, RestaurantPizza, Pizza
from flask_migrate import Migrate
from flask import Flask, request, make_response
from flask_restful import Api, Resource
import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATABASE = (
    os.environ.get("DB_URI")
    or os.environ.get("DATABASE_URL")
    or f"sqlite:///{os.path.join(BASE_DIR, 'app.db')}"
)

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = DATABASE
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.json.compact = False

migrate = Migrate(app, db)

db.init_app(app)


@app.route('/')
def index():
    return '<h1>Code challenge</h1>'


@app.get('/restaurants')
def get_restaurants():
    restaurants = Restaurant.query.all()
    restaurant_data = [
        {
            'id': restaurant.id,
            'name': restaurant.name,
            'address': restaurant.address
        }
        for restaurant in restaurants
    ]
    return make_response(restaurant_data, 200)


if __name__ == '__main__':
    debug_enabled = os.environ.get("FLASK_DEBUG", "").lower() in ("1", "true")
    app.run(port=5555, debug=debug_enabled)
