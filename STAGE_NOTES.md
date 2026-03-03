# Phase 4 Pizzas Challenge Notes

## Authoritative Source
- Primary requirements are defined in `README.md`.

## Deliverables Summary
- Implement model relationships:
  - `Restaurant` has many `RestaurantPizza` records.
  - `Restaurant` has many `Pizza` through `RestaurantPizza`.
  - `Pizza` has many `RestaurantPizza` records.
  - `Pizza` has many `Restaurant` through `RestaurantPizza`.
  - `RestaurantPizza` belongs to `Restaurant` and `Pizza`.
- Configure cascading behavior so deleting a restaurant removes associated `RestaurantPizza` rows.
- Add `RestaurantPizza.price` validation:
  - Must be between `1` and `30` (inclusive).

## Required API Endpoints
- `GET /restaurants`
  - Return array of restaurants with `id`, `name`, `address`.
- `GET /restaurants/<int:id>`
  - Return one restaurant with nested `restaurant_pizzas` and nested pizza details.
  - If not found: `{ "error": "Restaurant not found" }` with appropriate 4xx status.
- `DELETE /restaurants/<int:id>`
  - Delete restaurant and associated `restaurant_pizzas`.
  - Success returns empty response body with correct success status.
  - If not found: `{ "error": "Restaurant not found" }` with appropriate 4xx status.
- `GET /pizzas`
  - Return array of pizzas with `id`, `name`, `ingredients`.
- `POST /restaurant_pizzas`
  - Create a `RestaurantPizza` from `price`, `pizza_id`, `restaurant_id`.
  - Success returns created record including nested `pizza` and nested `restaurant`.
  - Validation failure returns `{ "errors": ["validation errors"] }` with appropriate 4xx status.

## Verification Targets
- Run API locally via `python server/app.py` on `localhost:5555`.
- Run tests with `pytest -x`.
- Keep responses JSON with correct HTTP status codes.
