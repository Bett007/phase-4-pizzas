# Local Run Steps

## API Setup
- `pipenv install`
- `pipenv shell`

## Database Setup
- `pipenv run flask --app server/app.py db upgrade head`
- `pipenv run python server/seed.py`

## Start API
- `pipenv run python server/app.py`

## Run Tests
- `pipenv run pytest -x`

## Quick Manual Route Check
- `pipenv run python server/manual_check.py`
