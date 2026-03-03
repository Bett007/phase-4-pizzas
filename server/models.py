from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import MetaData
from sqlalchemy.orm import validates
from sqlalchemy.ext.associationproxy import association_proxy
from sqlalchemy_serializer import SerializerMixin

metadata = MetaData(naming_convention={
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
})

db = SQLAlchemy(metadata=metadata)


class Restaurant(db.Model, SerializerMixin):
    __tablename__ = 'restaurants'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String)
    address = db.Column(db.String)

    restaurant_pizzas = db.relationship(
        'RestaurantPizza',
        back_populates='restaurant',
        cascade='all, delete-orphan'
    )
    pizzas = association_proxy('restaurant_pizzas', 'pizza')

    # add serialization rules

    def __repr__(self):
        return f'<Restaurant {self.name}>'

    def to_summary_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'address': self.address
        }

    def to_details_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'address': self.address,
            'restaurant_pizzas': [
                restaurant_pizza.to_dict_with_pizza()
                for restaurant_pizza in sorted(
                    self.restaurant_pizzas, key=lambda item: item.id
                )
            ]
        }


class Pizza(db.Model, SerializerMixin):
    __tablename__ = 'pizzas'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String)
    ingredients = db.Column(db.String)

    restaurant_pizzas = db.relationship(
        'RestaurantPizza',
        back_populates='pizza'
    )
    restaurants = association_proxy('restaurant_pizzas', 'restaurant')

    # add serialization rules

    def __repr__(self):
        return f'<Pizza {self.name}, {self.ingredients}>'

    def to_summary_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'ingredients': self.ingredients
        }


class RestaurantPizza(db.Model, SerializerMixin):
    __tablename__ = 'restaurant_pizzas'

    id = db.Column(db.Integer, primary_key=True)
    price = db.Column(db.Integer, nullable=False)
    restaurant_id = db.Column(
        db.Integer,
        db.ForeignKey('restaurants.id'),
        nullable=False
    )
    pizza_id = db.Column(
        db.Integer,
        db.ForeignKey('pizzas.id'),
        nullable=False
    )

    restaurant = db.relationship(
        'Restaurant',
        back_populates='restaurant_pizzas'
    )
    pizza = db.relationship(
        'Pizza',
        back_populates='restaurant_pizzas'
    )

    # add serialization rules

    # add validation
    @validates('price')
    def validate_price(self, key, value):
        if value < 1 or value > 30:
            raise ValueError('Price must be between 1 and 30')
        return value

    def __repr__(self):
        return f'<RestaurantPizza ${self.price}>'

    def to_dict_with_pizza(self):
        return {
            'id': self.id,
            'price': self.price,
            'pizza_id': self.pizza_id,
            'restaurant_id': self.restaurant_id,
            'pizza': self.pizza.to_summary_dict()
        }

    def to_dict_with_relationships(self):
        payload = self.to_dict_with_pizza()
        payload['restaurant'] = self.restaurant.to_summary_dict()
        return payload
