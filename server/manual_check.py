#!/usr/bin/env python3

from app import app


def main():
    client = app.test_client()

    checks = [
        ("GET", "/restaurants"),
        ("GET", "/restaurants/1"),
        ("GET", "/restaurants/99999"),
        ("DELETE", "/restaurants/99999"),
        ("GET", "/pizzas"),
    ]

    for method, path in checks:
        response = client.open(path, method=method)
        print(f"{method} {path} -> {response.status_code}")

    created = client.post(
        "/restaurant_pizzas",
        json={"price": 5, "pizza_id": 1, "restaurant_id": 1},
    )
    print(f"POST /restaurant_pizzas valid -> {created.status_code}")

    bad = client.post(
        "/restaurant_pizzas",
        json={"price": 0, "pizza_id": 1, "restaurant_id": 1},
    )
    print(f"POST /restaurant_pizzas invalid -> {bad.status_code}")


if __name__ == "__main__":
    main()
