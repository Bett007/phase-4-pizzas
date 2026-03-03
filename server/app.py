#!/usr/bin/env python3

from models import db, Restaurant, RestaurantPizza, Pizza
from flask_migrate import Migrate
from flask import Flask, request, make_response
from flask_restful import Api, Resource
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


@app.get('/restaurants/<int:restaurant_id>')
def get_restaurant_by_id(restaurant_id):
    restaurant = db.session.get(Restaurant, restaurant_id)
    if not restaurant:
        return make_response({'error': 'Restaurant not found'}, 404)

    restaurant_data = {
        'id': restaurant.id,
        'name': restaurant.name,
        'address': restaurant.address,
        'restaurant_pizzas': [
            {
                'id': restaurant_pizza.id,
                'price': restaurant_pizza.price,
                'pizza_id': restaurant_pizza.pizza_id,
                'restaurant_id': restaurant_pizza.restaurant_id,
                'pizza': {
                    'id': restaurant_pizza.pizza.id,
                    'name': restaurant_pizza.pizza.name,
                    'ingredients': restaurant_pizza.pizza.ingredients
                }
            }
            for restaurant_pizza in sorted(
                restaurant.restaurant_pizzas, key=lambda item: item.id
            )
        ]
    }
    return make_response(restaurant_data, 200)


@app.get('/pizzas')
def get_pizzas():
    pizzas = Pizza.query.all()
    pizza_data = [
        {
            'id': pizza.id,
            'name': pizza.name,
            'ingredients': pizza.ingredients
        }
        for pizza in pizzas
    ]
    return make_response(pizza_data, 200)


@app.post('/restaurant_pizzas')
def create_restaurant_pizza():
    data = request.get_json()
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

    response_data = {
        'id': restaurant_pizza.id,
        'price': restaurant_pizza.price,
        'pizza_id': restaurant_pizza.pizza_id,
        'restaurant_id': restaurant_pizza.restaurant_id,
        'pizza': {
            'id': restaurant_pizza.pizza.id,
            'name': restaurant_pizza.pizza.name,
            'ingredients': restaurant_pizza.pizza.ingredients
        },
        'restaurant': {
            'id': restaurant_pizza.restaurant.id,
            'name': restaurant_pizza.restaurant.name,
            'address': restaurant_pizza.restaurant.address
        }
    }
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
