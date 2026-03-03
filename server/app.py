#!/usr/bin/env python3

from models import db, Restaurant, RestaurantPizza, Pizza
from flask_migrate import Migrate
from flask import Flask, request, make_response
from sqlalchemy.exc import IntegrityError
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

with app.app_context():
    db.create_all()


@app.errorhandler(404)
def handle_not_found(error):
    return make_response({'error': 'Not found'}, 404)


@app.errorhandler(400)
def handle_bad_request(error):
    return make_response({'errors': ['validation errors']}, 400)


@app.route('/')
def index():
    return '<h1>Code challenge</h1>'


@app.get('/restaurants')
def get_restaurants():
    restaurants = Restaurant.query.all()
    restaurant_data = [restaurant.to_summary_dict() for restaurant in restaurants]
    return make_response(restaurant_data, 200)


@app.get('/restaurants/<int:restaurant_id>')
def get_restaurant_by_id(restaurant_id):
    restaurant = db.session.get(Restaurant, restaurant_id)
    if not restaurant:
        return make_response({'error': 'Restaurant not found'}, 404)

    restaurant_data = restaurant.to_details_dict()
    return make_response(restaurant_data, 200)


@app.get('/pizzas')
def get_pizzas():
    pizzas = Pizza.query.all()
    pizza_data = [pizza.to_summary_dict() for pizza in pizzas]
    return make_response(pizza_data, 200)


@app.post('/restaurant_pizzas')
def create_restaurant_pizza():
    data = request.get_json(silent=True) or {}
    required_fields = {'price', 'pizza_id', 'restaurant_id'}
    if not required_fields.issubset(data.keys()):
        return make_response({'errors': ['validation errors']}, 400)

    try:
        restaurant_pizza = RestaurantPizza(
            price=data.get('price'),
            pizza_id=data.get('pizza_id'),
            restaurant_id=data.get('restaurant_id')
        )
        db.session.add(restaurant_pizza)
        db.session.commit()
    except (ValueError, IntegrityError):
        db.session.rollback()
        return make_response({'errors': ['validation errors']}, 400)

    response_data = restaurant_pizza.to_dict_with_relationships()
    return make_response(response_data, 201)


@app.delete('/restaurants/<int:restaurant_id>')
def delete_restaurant(restaurant_id):
    restaurant = db.session.get(Restaurant, restaurant_id)
    if not restaurant:
        return make_response({'error': 'Restaurant not found'}, 404)

    db.session.delete(restaurant)
    db.session.commit()
    return make_response('', 204)


if __name__ == '__main__':
    debug_enabled = os.environ.get("FLASK_DEBUG", "").lower() in ("1", "true")
    app.run(port=5555, debug=debug_enabled)
